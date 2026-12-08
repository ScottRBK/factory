// Forgetful Plans & Fleet mod for herdr-app (read-only panel + one-click terminal jump).

import { View, div } from "gpui-kit";
import { v_flex, h_flex } from "gpui-base";
import {
  agents,
  checking,
  closeOverlay,
  exec,
  focused,
  home,
  panes,
  props,
  readTextFile,
  run,
  spaces,
  terminals,
  theme,
  window as appWindow,
} from "herdr";

const MAX_PLAN_TASK_QUERIES = 20;
const REFRESH_MS = 15000;
const FORGETFUL_BIN = "forgetful";
const FEATURE_OWNER_ROLE = "feature-owner";
const INVALID_SERVER_URL_MSG =
  "forgetful.server must be an HTTP(S) URL without credentials or query.";
const ROLE_ORDER = {
  foreman: 0,
  [FEATURE_OWNER_ROLE]: 1,
  research: 2,
  implementation: 3,
  review: 4,
};
const TASK_STATE_BUCKETS = {
  todo: "todo",
  doing: "doing",
  in_progress: "doing",
  waiting: "waiting",
  done: "done",
  cancelled: "cancelled",
};

function trimTrailingSlashes(path) {
  let end = path.length;
  while (end > 0 && path.codePointAt(end - 1) === 47) end -= 1;
  return path.slice(0, end);
}

function stepTomlQuote(ch, state) {
  if (state.quote === '"') {
    if (state.escaped) {
      state.escaped = false;
    } else if (ch === "\\") {
      state.escaped = true;
    } else if (ch === '"') {
      state.quote = null;
    }
    return false;
  }
  if (state.quote === "'") {
    if (ch === "'") state.quote = null;
    return false;
  }
  if (ch === '"' || ch === "'") {
    state.quote = ch;
    return false;
  }
  return ch === "#";
}

function stripTomlComment(line) {
  const state = { quote: null, escaped: false };
  for (let i = 0; i < line.length; i += 1) {
    if (stepTomlQuote(line[i], state)) return line.slice(0, i);
  }
  return line;
}

function parseTomlValue(raw) {
  const value = raw.trim();
  if (!value) throw new Error("Empty TOML value in [forgetful].");
  if (value.startsWith('"') && value.endsWith('"') && value.length >= 2) {
    return JSON.parse(value);
  }
  if (value.startsWith("'") && value.endsWith("'") && value.length >= 2) {
    return value.slice(1, -1);
  }
  if (/^[+-]?\d+$/.test(value)) {
    return Number.parseInt(value, 10);
  }
  if (value === "true") return true;
  if (value === "false") return false;
  throw new Error(`Unsupported TOML value in [forgetful]: ${value}`);
}

function validateSafeString(value, field, { allowLeadingDash = false } = {}) {
  if (typeof value !== "string" || !value.trim()) {
    throw new Error(`forgetful.${field} must be a non-empty string.`);
  }
  if (/[\x00-\x1f\x7f]/.test(value)) {
    throw new Error(`forgetful.${field} contains invalid control characters.`);
  }
  if (!allowLeadingDash && value.startsWith("-")) {
    throw new Error(`forgetful.${field} must not start with '-'.`);
  }
  return value;
}

function validateForgetfulExecutable(raw) {
  const exe = validateSafeString(raw, "executable");
  if (exe.includes("=")) {
    throw new Error("forgetful.executable must not contain '='.");
  }
  if (exe === FORGETFUL_BIN) return exe;
  if (exe.includes("\\")) {
    throw new Error(
      "forgetful.executable must be 'forgetful' or a clean absolute/~/ path to forgetful.",
    );
  }
  const isRooted = exe.startsWith("/") || exe.startsWith("~/");
  const segments = exe.split("/");
  if (!isRooted || segments.includes("..") || segments.at(-1) !== FORGETFUL_BIN) {
    throw new Error(
      "forgetful.executable must be 'forgetful' or an absolute/~/ path ending in /forgetful.",
    );
  }
  return exe;
}

function isLoopbackHost(hostname) {
  let host = hostname.toLowerCase();
  while (host.endsWith(".")) host = host.slice(0, -1);
  if (host === "localhost" || host === "[::1]") return true;
  const parts = host.split(".");
  if (parts.length !== 4) return false;
  return parts.every((part, idx) => {
    if (!/^\d{1,3}$/.test(part)) return false;
    const num = Number(part);
    return num >= 0 && num <= 255 && (idx > 0 || num === 127);
  });
}

function validateServerUrl(raw) {
  const url = validateSafeString(raw, "server");
  if (/\s/.test(url)) {
    throw new Error("forgetful.server must not contain whitespace.");
  }
  if (url.includes("?") || url.includes("#")) {
    throw new Error(INVALID_SERVER_URL_MSG);
  }
  let parsed;
  try {
    parsed = new URL(url);
  } catch {
    throw new Error(INVALID_SERVER_URL_MSG);
  }
  if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
    throw new Error(INVALID_SERVER_URL_MSG);
  }
  if (!parsed.hostname || parsed.username || parsed.password || parsed.search || parsed.hash) {
    throw new Error(INVALID_SERVER_URL_MSG);
  }
  if (parsed.protocol === "http:" && !isLoopbackHost(parsed.hostname)) {
    throw new Error(
      "Remote Forgetful requires HTTPS; HTTP is allowed only for localhost or a loopback host.",
    );
  }
  return url;
}

function parseTomlHeader(line) {
  if (line.startsWith("[[") && line.endsWith("]]")) {
    return line.slice(2, -2).trim();
  }
  if (line.startsWith("[") && line.endsWith("]")) {
    return line.slice(1, -1).trim();
  }
  return null;
}

function extractForgetfulSection(tomlText) {
  let section = "";
  const raw = {};
  for (const rawLine of tomlText.split(/\r?\n/)) {
    const line = stripTomlComment(rawLine).trim();
    if (!line) continue;
    const nextSection = parseTomlHeader(line);
    if (nextSection !== null) {
      section = nextSection;
      continue;
    }
    if (section !== FORGETFUL_BIN) continue;
    const eq = line.indexOf("=");
    if (eq <= 0) continue;
    raw[line.slice(0, eq).trim()] = parseTomlValue(line.slice(eq + 1));
  }
  return raw;
}

function buildForgetfulConfig(raw) {
  if (Object.keys(raw).length === 0) {
    throw new Error("No [forgetful] configuration found in .factory/factory.toml.");
  }
  const method = raw.method ?? "cli";
  if (method !== "cli") {
    throw new Error(`Unsupported forgetful.method '${method}' (expected 'cli').`);
  }
  const instance = raw.instance ?? "local";
  if (instance !== "local" && instance !== "server") {
    throw new Error(`Unsupported forgetful.instance '${instance}'.`);
  }
  const executable =
    raw.executable === undefined ? FORGETFUL_BIN : validateForgetfulExecutable(raw.executable);
  const projectId = raw.project_id ?? null;
  if (projectId !== null && (!Number.isInteger(projectId) || projectId <= 0)) {
    throw new Error("forgetful.project_id must be a positive integer.");
  }
  if (instance === "local") {
    const database = validateSafeString(raw.database, "database");
    if (!database.startsWith("/")) {
      throw new Error("forgetful.database must be an absolute path for local mode.");
    }
    return { method, instance, executable, database, server: null, projectId };
  }
  return {
    method,
    instance,
    executable,
    database: null,
    server: validateServerUrl(raw.server),
    projectId,
  };
}

export function parseForgetfulToml(tomlText) {
  if (typeof tomlText !== "string") {
    throw new TypeError("Missing .factory/factory.toml contents.");
  }
  return buildForgetfulConfig(extractForgetfulSection(tomlText));
}

function inferRole(term, depth) {
  const explicit = term.labels?.["factory.role"];
  if (typeof explicit === "string" && explicit.trim()) return explicit.trim();
  const argv = Array.isArray(term.argv) ? term.argv : [];
  const idx = argv.findIndex(
    (part) => typeof part === "string" && part.endsWith("/launch-role"),
  );
  if (idx >= 0) {
    for (let i = idx + 1; i < argv.length; i += 1) {
      const token = argv[i];
      if (typeof token === "string" && token && !token.startsWith("-")) {
        return token;
      }
    }
  }
  const hint = `${term.name ?? ""} ${term.template ?? ""}`.toLowerCase();
  for (const role of ["foreman", FEATURE_OWNER_ROLE, "research", "implementation", "review"]) {
    if (hint.includes(role)) return role;
  }
  if (depth === 0) return "foreman";
  if (depth === 1) return FEATURE_OWNER_ROLE;
  return "worker";
}

function inferMachine(term, spaceById) {
  const spaceId = term.labels?.["herdr.space"];
  if (spaceId && spaceById.has(spaceId)) {
    return spaceById.get(spaceId).machine ?? null;
  }
  const addr = term.address ?? "";
  const slash = addr.indexOf("/");
  return slash > 0 ? addr.slice(0, slash) : null;
}

function readTermStatus(term) {
  if (typeof term?.status === "string" && term.status) return term.status;
  if (typeof term?.status?.word === "string" && term.status.word) return term.status.word;
  return "unknown";
}

function readTermReport(term) {
  if (typeof term?.report === "string" && term.report.trim()) return term.report.trim();
  const obj = term?.report ?? term?.status;
  if (obj && typeof obj === "object") {
    const msg = obj.msg ?? obj.title ?? obj.kind;
    if (typeof msg === "string" && msg.trim()) return msg.trim();
  }
  return null;
}

function normalizeTrustedWorkspaces(trustedWorkspaces) {
  if (!Array.isArray(trustedWorkspaces) || trustedWorkspaces.length === 0) return null;
  const allowed = new Set();
  for (const entry of trustedWorkspaces) {
    if (typeof entry === "string" && entry.trim()) {
      allowed.add(trimTrailingSlashes(entry.trim()));
    }
  }
  return allowed;
}

function resolveWorkspaceForTerm(term, byAddr) {
  const visited = new Set();
  let cur = term;
  let depth = 0;
  while (cur?.address && !visited.has(cur.address)) {
    visited.add(cur.address);
    if (!cur.parent) {
      const ws = cur.labels?.["factory.workspace"];
      const role = cur.labels?.["factory.role"];
      if (typeof ws === "string" && ws.trim() && (!role || role === "foreman")) {
        return { workspace: ws.trim(), depth };
      }
      return null;
    }
    cur = byAddr.get(cur.parent);
    depth += 1;
  }
  return null;
}

function groupTerminalsByWorkspace(live, byAddr, spaceById, allowedWorkspaces) {
  const groups = new Map();
  for (const term of live) {
    const resolved = resolveWorkspaceForTerm(term, byAddr);
    if (!resolved) continue;
    const normalized = trimTrailingSlashes(resolved.workspace);
    if (allowedWorkspaces && !allowedWorkspaces.has(normalized)) continue;
    if (!groups.has(resolved.workspace)) {
      groups.set(resolved.workspace, {
        workspace: resolved.workspace,
        label: resolved.workspace.split("/").findLast(Boolean) || resolved.workspace,
        machine: inferMachine(term, spaceById),
        terminals: [],
      });
    }
    const group = groups.get(resolved.workspace);
    if (!group.machine) group.machine = inferMachine(term, spaceById);
    group.terminals.push({ term, depthHint: resolved.depth });
  }
  return groups;
}

function sortWorkspaceTerms(a, b) {
  const ra = ROLE_ORDER[inferRole(a, 0)] ?? 9;
  const rb = ROLE_ORDER[inferRole(b, 0)] ?? 9;
  const na = String(a.name ?? a.address);
  const nb = String(b.name ?? b.address);
  return ra - rb || na.localeCompare(nb);
}

function appendFleetNode(term, depth, prefix, childrenOf, seen, fleet) {
  if (seen.has(term.address)) return;
  seen.add(term.address);
  fleet.push({
    address: term.address,
    name: term.name || term.template || term.program?.name || term.address,
    role: inferRole(term, depth),
    depth,
    prefix,
    status: readTermStatus(term),
    report: readTermReport(term),
    title: typeof term.title === "string" ? term.title : "",
    focused: Boolean(term.focused),
  });
  const kids = [...(childrenOf.get(term.address) ?? [])].sort(sortWorkspaceTerms);
  for (let idx = 0; idx < kids.length; idx += 1) {
    const last = idx === kids.length - 1;
    const branch = `${depth === 0 ? "" : "  "}${last ? "└ " : "├ "}`;
    appendFleetNode(kids[idx], depth + 1, `${prefix}${branch}`, childrenOf, seen, fleet);
  }
}

function buildSortedFleet(group) {
  const members = new Map(group.terminals.map((entry) => [entry.term.address, entry.term]));
  const childrenOf = new Map();
  const roots = [];
  for (const { term } of group.terminals) {
    const parentAddr = term.parent;
    if (parentAddr && members.has(parentAddr)) {
      if (!childrenOf.has(parentAddr)) childrenOf.set(parentAddr, []);
      childrenOf.get(parentAddr).push(term);
    } else {
      roots.push(term);
    }
  }
  roots.sort(sortWorkspaceTerms);
  const fleet = [];
  const seen = new Set();
  for (const root of roots) {
    appendFleetNode(root, 0, "", childrenOf, seen, fleet);
  }
  return fleet;
}

export function discoverWorkspaces(
  terminalList = [],
  spaceList = [],
  trustedWorkspaces = null,
) {
  const live = terminalList.filter((t) => t && t.state !== "finished" && t.address);
  const byAddr = new Map(live.map((t) => [t.address, t]));
  const spaceById = new Map((spaceList || []).map((s) => [s.id, s]));
  const allowedWorkspaces = normalizeTrustedWorkspaces(trustedWorkspaces);
  const groups = groupTerminalsByWorkspace(live, byAddr, spaceById, allowedWorkspaces);
  const result = [];
  for (const group of groups.values()) {
    result.push({
      workspace: group.workspace,
      label: group.label,
      machine: group.machine,
      fleet: buildSortedFleet(group),
    });
  }
  return result.sort((a, b) => a.workspace.localeCompare(b.workspace));
}

export function resolveExecutablePath(workspace, configured, userHome = "") {
  const exe = validateForgetfulExecutable(configured || FORGETFUL_BIN);
  if (exe.startsWith("~/")) {
    if (!userHome) throw new Error("Cannot expand '~' without local home path.");
    const safeHome = validateSafeString(userHome, "home");
    if (safeHome.includes("=")) {
      throw new Error("forgetful.home must not contain '='.");
    }
    return `${trimTrailingSlashes(safeHome)}${exe.slice(1)}`;
  }
  return exe;
}

export function buildForgetfulCommand(workspace, config, toolName, toolArgs, resolvedExe) {
  const safeWorkspace = validateSafeString(workspace, "workspace");
  const safeExe = validateForgetfulExecutable(resolvedExe);
  const safeTool = validateSafeString(toolName, "tool");
  const factoryDir = `${trimTrailingSlashes(safeWorkspace)}/.factory`;
  const configDir = `${factoryDir}/cli-config`;
  const envPairs = [
    "-u",
    "FORGETFUL_TOKEN",
    `XDG_CONFIG_HOME=${configDir}`,
  ];
  const targetFlags = [];
  if (config.instance === "local") {
    envPairs.push(
      "DATABASE=SQLite",
      `SQLITE_PATH=${validateSafeString(config.database, "database")}`,
      "SQLITE_MEMORY=false",
      "PLANNING_ENABLED=true",
    );
    targetFlags.push("--local");
  } else {
    targetFlags.push("--server", validateServerUrl(config.server));
  }
  return {
    command: "env",
    args: [
      ...envPairs,
      safeExe,
      "call",
      safeTool,
      "--args",
      JSON.stringify(toolArgs ?? {}),
      ...targetFlags,
      "--json",
    ],
    cwd: factoryDir,
  };
}

function tryParseForgetfulObject(text) {
  try {
    const parsed = JSON.parse(text);
    if (!parsed || typeof parsed !== "object") return null;
    if (parsed.error) throw new Error(String(parsed.error));
    return parsed;
  } catch (err) {
    if (err instanceof SyntaxError) return null;
    throw err;
  }
}

export function parseForgetfulJson(stdout) {
  const text = (stdout ?? "").trim();
  if (!text) throw new Error("Empty reply from Forgetful CLI.");
  const direct = tryParseForgetfulObject(text);
  if (direct) return direct;
  for (const line of text.split(/\r?\n/).reverse()) {
    const trimmed = line.trim();
    if (!trimmed.startsWith("{")) continue;
    const parsed = tryParseForgetfulObject(trimmed);
    if (parsed) return parsed;
  }
  throw new Error("Invalid JSON output from Forgetful CLI.");
}

function accumulateTask(counts, task) {
  const state = String(task?.state ?? "todo").toLowerCase();
  const bucket = TASK_STATE_BUCKETS[state];
  if (bucket) counts[bucket] += 1;
  if (task?.blocked || state === "blocked") counts.blocked += 1;
  if (Number.isFinite(task?.criteria_met)) counts.criteriaMet += task.criteria_met;
  if (Number.isFinite(task?.criteria_total)) counts.criteriaTotal += task.criteria_total;
  if (typeof task?.assigned_agent === "string" && task.assigned_agent.trim()) {
    counts.claims.push({
      taskId: task.id,
      title: task.title ?? "",
      agent: task.assigned_agent.trim(),
    });
  }
}

export function summarizeTasks(tasks = []) {
  const counts = {
    todo: 0,
    doing: 0,
    waiting: 0,
    blocked: 0,
    done: 0,
    cancelled: 0,
    criteriaMet: 0,
    criteriaTotal: 0,
    claims: [],
  };
  for (const task of tasks) {
    accumulateTask(counts, task);
  }
  return {
    ...counts,
    unmetCriteria: Math.max(0, counts.criteriaTotal - counts.criteriaMet),
  };
}

export function openTerminal(address, { paneList = panes(), agentList = agents() } = {}) {
  if (!address) return null;
  if (paneList.some((p) => p.terminal === address)) {
    return run("pane.focus", { terminal: address });
  }
  if (agentList.some((a) => a.address === address)) {
    return run("agent.focus", { terminal: address });
  }
  return run("terminal.peek", { terminal: address });
}

function statusColor(t, status) {
  if (status === "working") return t.working ?? t.accent;
  if (status === "blocked") return t.blocked ?? t.accent;
  if (status === "error") return t.error ?? t.blocked ?? t.unknown;
  if (status === "done") return t.done ?? t.accent;
  if (status === "idle") return t.idle ?? t.muted;
  return t.unknown ?? t.dim;
}

function taskRowColor(t, state, blocked) {
  if (blocked) return t.blocked ?? t.accent;
  if (state === "done") return t.done ?? t.muted;
  if (state === "doing" || state === "in_progress") return t.working ?? t.accent;
  return t.dim;
}

function planStatusColor(t, status) {
  if (status === "active") return t.working ?? t.accent;
  if (status === "completed") return t.done ?? t.muted;
  return t.idle ?? t.dim;
}

export default class ForgetfulFactoryMod extends View {
  init(_props, cx) {
    this.selectedWorkspace = null;
    this.showAllPlans = false;
    this.loading = false;
    this.error = null;
    this.plans = [];
    this.tasksByPlan = {};
    this.connectionSummary = null;
    this.requestSeq = 0;
    this.wasHidden = false;
    if (checking()) return;
    cx.timer.every(REFRESH_MS, (timerCx) => {
      if (appWindow()?.visible === false) {
        this.wasHidden = true;
        return;
      }
      if (this.loading) return;
      this.refresh(timerCx);
    });
    this.refresh(cx);
  }

  activeWorkspace(workspaces) {
    if (!workspaces.length) return null;
    if (this.selectedWorkspace) {
      const kept = workspaces.find((w) => w.workspace === this.selectedWorkspace);
      if (kept) return kept;
    }
    const currentTerm = focused()?.terminal;
    if (currentTerm) {
      const byFocus = workspaces.find((w) =>
        w.fleet.some((member) => member.address === currentTerm),
      );
      if (byFocus) return byFocus;
    }
    return workspaces[0];
  }

  async resolveExecutable(workspace, config, machine) {
    const configured = resolveExecutablePath(
      workspace,
      config.executable,
      machine ? "" : home(),
    );
    if (config.executable && config.executable !== FORGETFUL_BIN) {
      return configured;
    }
    const base = trimTrailingSlashes(workspace);
    const bundled = `${base}/.factory/runtime/forgetful/bin/forgetful`;
    try {
      const probe = await exec("test", ["-x", bundled], {
        cwd: `${base}/.factory`,
        on: machine,
        timeout: 5000,
      });
      if (probe.code === 0) return bundled;
    } catch {
      // Fall back to the configured executable on PATH.
    }
    return configured;
  }

  async runForgetful(workspace, config, machine, exe, toolName, toolArgs) {
    const spec = buildForgetfulCommand(workspace, config, toolName, toolArgs, exe);
    const res = await exec(spec.command, spec.args, {
      cwd: spec.cwd,
      on: machine,
      timeout: 15000,
    });
    if (res.code !== 0) {
      const detail = (res.stderr || res.stdout || `exit code ${res.code}`).trim();
      throw new Error(`Forgetful ${toolName} failed: ${detail}`);
    }
    return parseForgetfulJson(res.stdout);
  }

  async fetchWorkspacePlans(active, config, exe) {
    const listArgs = config.projectId ? { project_id: config.projectId } : {};
    const listData = await this.runForgetful(
      active.workspace, config, active.machine, exe, "list_plans", listArgs,
    );
    const rawPlans = Array.isArray(listData.plans) ? listData.plans : [];
    const scopedPlans = config.projectId
      ? rawPlans.filter((p) => p.project_id === config.projectId)
      : rawPlans;
    return this.showAllPlans
      ? scopedPlans
      : scopedPlans.filter((p) => p.status === "draft" || p.status === "active");
  }

  async loadWorkspaceState(active, seq) {
    const tomlPath = `${trimTrailingSlashes(active.workspace)}/.factory/factory.toml`;
    const tomlText = await readTextFile(tomlPath, { on: active.machine });
    if (tomlText === null) {
      throw new Error(`Missing configuration file: ${tomlPath}`);
    }
    const config = parseForgetfulToml(tomlText);
    const exe = await this.resolveExecutable(active.workspace, config, active.machine);
    const visiblePlans = await this.fetchWorkspacePlans(active, config, exe);

    const tasksByPlan = {};
    for (const plan of visiblePlans.slice(0, MAX_PLAN_TASK_QUERIES)) {
      if (seq !== this.requestSeq) return;
      const reply = await this.runForgetful(
        active.workspace, config, active.machine, exe,
        "query_tasks", { plan_id: plan.id },
      );
      tasksByPlan[String(plan.id)] = Array.isArray(reply?.tasks) ? reply.tasks : [];
    }

    if (seq !== this.requestSeq) return;
    this.plans = visiblePlans;
    this.tasksByPlan = tasksByPlan;
    const mode = config.instance === "local" ? "local" : "server";
    this.connectionSummary = `${mode} · project ${config.projectId ?? "all"}`;
    this.error = null;
  }

  refresh(cx) {
    const workspaces = discoverWorkspaces(
      terminals(), spaces(), props()?.trustedWorkspaces,
    );
    const active = this.activeWorkspace(workspaces);
    const seq = ++this.requestSeq;
    if (!active) {
      this.loading = false;
      this.error = null;
      this.plans = [];
      this.tasksByPlan = {};
      this.connectionSummary = null;
      cx.notify();
      return;
    }
    this.selectedWorkspace = active.workspace;
    this.loading = true;
    this.error = null;
    cx.notify();

    cx.spawn(async (spawnCx) => {
      try {
        await this.loadWorkspaceState(active, seq);
      } catch (err) {
        if (seq === this.requestSeq) {
          this.error = err instanceof Error ? err.message : String(err);
        }
      } finally {
        if (seq === this.requestSeq) {
          this.loading = false;
          spawnCx.notify();
        }
      }
    });
  }

  renderBadge(t, text, color) {
    return div()
      .flex_none()
      .px(6)
      .py(2)
      .rounded(5)
      .bg(`${color}24`)
      .text_size(10.5)
      .font_semibold()
      .text_color(color)
      .child(text);
  }

  renderTaskRow(t, planId, task) {
    const state = String(task.state ?? "todo");
    const blocked = task.blocked || state === "blocked";
    const color = taskRowColor(t, state, blocked);
    return h_flex()
      .id(`task-${planId}-${task.id}`)
      .gap(6)
      .items_center()
      .text_size(11.5)
      .child(div().flex_none().text_color(color).child(`[${state}]`))
      .child(
        div()
          .flex_1()
          .min_w(0)
          .truncate()
          .text_color(t.foreground)
          .child(task.title ?? ""),
      )
      .when(Boolean(task.assigned_agent), (row) =>
        row.child(
          div()
            .flex_none()
            .text_size(10.5)
            .text_color(t.dim)
            .child(task.assigned_agent),
        ),
      )
      .when(blocked, (row) =>
        row.child(this.renderBadge(t, "blocked", t.blocked ?? t.accent)),
      );
  }

  renderPlanCard(t, plan) {
    const tasks = this.tasksByPlan[String(plan.id)] ?? [];
    const summary = summarizeTasks(tasks);
    const planColor = planStatusColor(t, plan.status);
    const stats = [
      `todo:${summary.todo}`,
      `doing:${summary.doing}`,
      ...(summary.waiting ? [`waiting:${summary.waiting}`] : []),
      ...(summary.blocked ? [`blocked:${summary.blocked}`] : []),
      `done:${summary.done}`,
    ];
    const criteriaColor = summary.unmetCriteria > 0
      ? (t.blocked ?? t.accent)
      : (t.done ?? t.dim);
    return v_flex()
      .id(`plan-${plan.id}`)
      .p(10)
      .gap(6)
      .rounded(8)
      .bg(t.raised)
      .border(1)
      .border_color(t.border)
      .child(
        h_flex()
          .gap(8)
          .items_center()
          .justify_between()
          .child(
            div()
              .flex_1()
              .min_w(0)
              .truncate()
              .font_semibold()
              .text_color(t.foreground)
              .child(`#${plan.id} ${plan.title ?? "Untitled plan"}`),
          )
          .child(this.renderBadge(t, String(plan.status ?? "draft"), planColor)),
      )
      .when(Boolean(plan.external_ref), (el) =>
        el.child(div().text_size(11).text_color(t.dim).truncate().child(plan.external_ref)),
      )
      .child(
        h_flex()
          .gap(8)
          .items_center()
          .children(stats.map((item) => div().text_size(11).text_color(t.muted).child(item)))
          .when(summary.criteriaTotal > 0, (el) =>
            el.child(
              div()
                .text_size(11)
                .text_color(criteriaColor)
                .child(`criteria:${summary.criteriaMet}/${summary.criteriaTotal}`),
            ),
          ),
      )
      .when(summary.claims.length > 0, (el) =>
        el.child(
          h_flex()
            .gap(6)
            .items_center()
            .children(
              summary.claims.map((c) =>
                div()
                  .text_size(10.5)
                  .text_color(t.accent)
                  .child(`claimed:${c.agent}`),
              ),
            ),
        ),
      )
      .when(tasks.length > 0, (el) =>
        el.child(
          v_flex()
            .pt(4)
            .gap(3)
            .border_t(1)
            .border_color(t.border)
            .children(tasks.map((task) => this.renderTaskRow(t, plan.id, task))),
        ),
      );
  }

  renderFleetMember(t, member, paneList, agentList) {
    const color = statusColor(t, member.status);
    return h_flex()
      .id(`term-${member.address}`)
      .px(8)
      .py(5)
      .gap(8)
      .rounded(7)
      .items_center()
      .cursor_pointer()
      .when(member.focused, (el) => el.bg(t.selected))
      .hover((s) => s.bg(t.hover))
      .on_click(() => openTerminal(member.address, { paneList, agentList }))
      .child(
        div()
          .flex_1()
          .min_w(0)
          .truncate()
          .text_size(12.5)
          .text_color(member.focused ? t.foreground : t.muted)
          .child(`${member.prefix}${member.name}`),
      )
      .child(div().flex_none().text_size(10.5).text_color(t.dim).child(member.role))
      .when(Boolean(member.report), (el) =>
        el.child(
          div()
            .max_w(160)
            .truncate()
            .text_size(10.5)
            .text_color(t.dim)
            .child(member.report),
        ),
      )
      .child(this.renderBadge(t, member.status, color));
  }

  renderHeader(t, overlayId) {
    return h_flex()
      .px(12)
      .py(10)
      .gap(8)
      .flex_none()
      .items_center()
      .justify_between()
      .bg(t.chrome)
      .border_b(1)
      .border_color(t.border)
      .child(
        v_flex()
          .min_w(0)
          .gap(2)
          .child(div().font_semibold().text_size(13.5).child("Forgetful Plans & Fleet"))
          .when(Boolean(this.connectionSummary), (el) =>
            el.child(div().text_size(11).text_color(t.dim).child(this.connectionSummary)),
          ),
      )
      .child(
        h_flex()
          .gap(6)
          .items_center()
          .child(
            div()
              .id("filter-toggle")
              .px(8)
              .py(4)
              .rounded(6)
              .bg(t.raised)
              .cursor_pointer()
              .text_size(11.5)
              .text_color(t.muted)
              .hover((s) => s.bg(t.hover).text_color(t.foreground))
              .on_click((_e, clickCx) => {
                this.showAllPlans = !this.showAllPlans;
                this.refresh(clickCx);
              })
              .child(this.showAllPlans ? "Showing: All" : "Showing: Open"),
          )
          .child(
            div()
              .id("refresh-btn")
              .px(8)
              .py(4)
              .rounded(6)
              .bg(t.raised)
              .cursor_pointer()
              .text_size(11.5)
              .text_color(t.foreground)
              .hover((s) => s.bg(t.hover))
              .on_click((_e, clickCx) => this.refresh(clickCx))
              .child(this.loading ? "Refreshing..." : "Refresh"),
          )
          .when(Boolean(overlayId), (el) =>
            el.child(
              div()
                .id("close-overlay-btn")
                .px(8)
                .py(4)
                .rounded(6)
                .cursor_pointer()
                .text_color(t.muted)
                .hover((s) => s.bg(t.hover).text_color(t.foreground))
                .on_click(() => closeOverlay(overlayId))
                .child("×"),
            ),
          ),
      );
  }

  renderWorkspaceTabs(t, workspaces, active) {
    return h_flex()
      .px(12)
      .py(8)
      .gap(6)
      .flex_none()
      .border_b(1)
      .border_color(t.border)
      .children(
        workspaces.map((ws, index) => {
          const selected = active?.workspace === ws.workspace;
          return div()
            .id(`ws-${index}`)
            .px(8)
            .py(4)
            .rounded(6)
            .cursor_pointer()
            .text_size(11.5)
            .bg(selected ? t.selected : t.raised)
            .text_color(selected ? t.foreground : t.muted)
            .hover((s) => s.bg(t.hover))
            .on_click((_e, clickCx) => {
              this.selectedWorkspace = ws.workspace;
              this.refresh(clickCx);
            })
            .child(ws.label);
        }),
      );
  }

  renderWorkspaceBody(t, active, paneList, agentList) {
    return v_flex()
      .id("content-scroll")
      .flex_1()
      .min_h(0)
      .p(12)
      .gap(12)
      .overflow_y_scrollbar()
      .when(!active, (el) =>
        el.child(
          div()
            .p(12)
            .rounded(8)
            .bg(t.raised)
            .text_color(t.muted)
            .child(
              "No active Factory terminals found. Start Foreman with runtime = 'herdr' "
              + "(factory.workspace label) to inspect plans and fleet terminals.",
            ),
        ),
      )
      .when(Boolean(this.error), (el) =>
        el.child(
          div()
            .p(10)
            .rounded(8)
            .border(1)
            .border_color(t.blocked ?? t.border)
            .text_size(12)
            .text_color(t.blocked ?? t.foreground)
            .child(this.error),
        ),
      )
      .when(Boolean(active), (el) =>
        el
          .child(
            v_flex()
              .gap(6)
              .child(
                h_flex()
                  .justify_between()
                  .items_center()
                  .child(
                    div()
                      .text_size(11.5)
                      .font_semibold()
                      .text_color(t.dim)
                      .child("PLANS"),
                  )
                  .child(
                    div()
                      .text_size(11)
                      .text_color(t.dim)
                      .child(`${this.plans.length} shown`),
                  ),
              )
              .when(this.plans.length === 0 && !this.loading && !this.error, (box) =>
                box.child(div().text_size(12).text_color(t.dim).child("No matching plans.")),
              )
              .children(this.plans.map((plan) => this.renderPlanCard(t, plan))),
          )
          .child(
            v_flex()
              .gap(6)
              .child(
                h_flex()
                  .justify_between()
                  .items_center()
                  .child(
                    div()
                      .text_size(11.5)
                      .font_semibold()
                      .text_color(t.dim)
                      .child("FLEET"),
                  )
                  .child(
                    div()
                      .text_size(11)
                      .text_color(t.dim)
                      .child(`${active.fleet.length} live terminals`),
                  ),
              )
              .children(
                active.fleet.map((member) =>
                  this.renderFleetMember(t, member, paneList, agentList),
                ),
              ),
          ),
      );
  }

  render(cx) {
    if (this.wasHidden && appWindow()?.visible !== false && !checking()) {
      this.wasHidden = false;
      this.refresh(cx);
    }
    const t = theme();
    const paneList = panes();
    const agentList = agents();
    const workspaces = discoverWorkspaces(
      terminals(), spaces(), props()?.trustedWorkspaces,
    );
    const active = this.activeWorkspace(workspaces);
    const overlayId = props()?.overlay;

    return v_flex()
      .id("forgetful-factory-root")
      .size_full()
      .min_h(0)
      .bg(t.surface)
      .text_size(13)
      .text_color(t.foreground)
      .child(this.renderHeader(t, overlayId))
      .when(workspaces.length > 0, (el) =>
        el.child(this.renderWorkspaceTabs(t, workspaces, active)),
      )
      .child(this.renderWorkspaceBody(t, active, paneList, agentList));
  }
}
