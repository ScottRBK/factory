"""The watch log: what the watch shows, with times and error traces, in a private file."""
import os
import re
import stat
import tempfile
import time
import unittest
from datetime import date, timedelta
from pathlib import Path

from test_planning_watch import PlanningWatchFixture

from forgetful_factory.factory.adapters.watch_log import WatchLog

# What gh printed when api.github.com could not be reached on 2 December.
NETWORK = ('error connecting to api.github.com\n'
           'check your internet connection or https://githubstatus.com')
PI_FAILURE = 'Agent failed: Connection error.: read ECONNRESET'


class WatchLogTests(PlanningWatchFixture):
    def log(self):
        return (self.workspace / '.factory/runtime/watch/watch.log').read_text()

    def test_a_failed_read_is_kept_with_its_time_and_trace_beside_pi_failures(self):
        # Arrange: GitHub cannot be reached, and Pi's own library reports a failure.
        self.script({'team/app': [NETWORK]})
        self.env['WATCH_PI_STDERR'] = PI_FAILURE
        process = self.start('--new-only')
        self.wait_until(process, lambda: len(self.alerts()) == 1)
        # Act
        code, _, screen = self.stop(process)
        # Assert: the log has each line with its time; the screen is as before.
        log = self.log()
        self.assertEqual(code, 130, screen)
        failure = re.search(r'(?m)^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\S* ERROR GitHub team/app/'
                            r'issues\S*: gh failed: error connecting to api.github.com$', log)
        self.assertIsNotNone(failure, log)
        trace = log[failure.end():]
        self.assertIn('Traceback (most recent call last)', trace)
        self.assertIn('in list_open', trace)
        self.assertRegex(log, r'(?m)^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\S* INFO '
                              r'Foreman session ready')
        self.assertRegex(log, r'(?m)^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\S* WARNING '
                              + re.escape(PI_FAILURE) + '$')
        self.assertIn(PI_FAILURE, screen)
        self.assertIn('gh failed: error connecting', screen)
        self.assertNotIn('Traceback', screen)
        folder = self.workspace / '.factory/runtime/watch'
        self.assertEqual(stat.S_IMODE(folder.stat().st_mode), 0o700)

    def test_a_watch_stopped_by_an_error_leaves_the_error_and_its_trace(self):
        # Arrange: the alert for a failed read cannot be delivered, which stops the watch.
        self.script({'team/app': [NETWORK]})
        self.env['WATCH_SEND_FAIL'] = '1'
        process = self.start('--new-only')
        # Act
        _, screen = process.communicate(timeout=15)
        # Assert
        log = self.log()
        self.assertEqual(process.returncode, 1, screen)
        stopped = re.search(r'(?m)^\S+ \S+ ERROR Watch stopped: .*delivery failed.*$', log)
        self.assertIsNotNone(stopped, log)
        self.assertIn('Traceback (most recent call last)', log[stopped.end():])
        self.assertNotIn('Traceback', screen)

    @unittest.skipUnless(Path('/dev/full').exists(), 'needs /dev/full')
    def test_a_log_that_cannot_be_written_does_not_stop_the_watch(self):
        # Arrange: each write to the log fails, as on a full disk.
        folder = self.workspace / '.factory/runtime/watch'
        folder.mkdir(parents=True, mode=0o700, exist_ok=True)
        (folder / 'watch.log').symlink_to('/dev/full')
        self.script({'team/app': [NETWORK]})
        process = self.start('--new-only')
        self.wait_until(process, lambda: len(self.alerts()) == 1)
        # Act
        code, _, screen = self.stop(process)
        # Assert: one short warning; the watch went on and stopped for its own reason.
        self.assertEqual(code, 130, screen)
        self.assertEqual(screen.count('Warning: watch log failed: '), 1, screen)
        self.assertIn('watching continues without a log.', screen)
        self.assertNotIn('Logging error', screen)
        self.assertNotIn('Traceback', screen)


class WatchLogRetentionTests(unittest.TestCase):
    def test_a_new_day_keeps_today_and_the_two_newest_earlier_days(self):
        # Arrange: the last line was written 4 days ago, and older days have files.
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        folder = Path(temporary.name) / '.factory/runtime/watch'
        folder.mkdir(parents=True, mode=0o700)
        current = folder / 'watch.log'
        current.write_text('4 days ago\n')
        written = time.time() - 4 * 24 * 3600
        os.utime(current, (written, written))

        def day(days_ago):
            return (date.today() - timedelta(days=days_ago)).isoformat()

        for days_ago in (5, 6, 7):
            (folder / f'watch.log.{day(days_ago)}').write_text(f'{days_ago} days ago\n')
        # Act
        log = WatchLog(Path(temporary.name))
        log.info('today')
        log.close()
        # Assert
        self.assertEqual(sorted(path.name for path in folder.iterdir()),
                         ['watch.log', f'watch.log.{day(5)}', f'watch.log.{day(4)}'])
        self.assertRegex(current.read_text(), r'^\S+ \S+ INFO today\n$')
        self.assertEqual((folder / f'watch.log.{day(4)}').read_text(), '4 days ago\n')
