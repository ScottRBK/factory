// Forgetful Plans & Fleet mod for herdr-app (plans-first master-detail + live agent correlation).

import { View, div, image, svg } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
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
  settings,
  spaces,
  terminals,
  theme,
  window as appWindow,
} from "herdr";

const FORGETFUL_BIN = "forgetful";
const MOD_NAME = "forgetful-factory";
const FEATURE_OWNER_ROLE = "feature-owner";
const WIDE_MIN_PX = 620;
const TICK_MS = 5000;
const HTTP_REFRESH_MS = 5000;
const CLI_REFRESH_MS = 30000;
const LOAD_TIMEOUT_MS = 20000;
const CLI_POOL_CONCURRENCY = 4;
const NEXT_PREVIEW_COUNT = 3;
const STRIP_PREVIEW_COUNT = 4;
const CACHE_PREFIX = "forgetful.board.v2:";
const SPINNER_SVG = "mods/workspace-chrome/spinner.svg";
const CHECK_SVG = "mods/workspace-chrome/check.svg";
const CIRCLE_CHECK_SVG = "mods/workspace-chrome/circle-check.svg";
const CHEVRON_RIGHT_SVG = "mods/workspace-chrome/chevron-right.svg";
const CHEVRON_DOWN_SVG = "mods/workspace-chrome/chevron-down.svg";
const PANEL_RIGHT_SVG = "mods/workspace-chrome/panel-right.svg";
const TAB_LAYERS_SVG = "mods/workspace-chrome/layers.svg";
const FLOAT_WINDOW_SVG = "mods/workspace-chrome/square.svg";
const CLOSE_SVG = "mods/workspace-chrome/x.svg";
const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const WORKTREE_RE = /\/\.factory\/worktrees\/([^/]+)(?:\/|$)/;
const INVALID_SERVER_URL_MSG =
  "forgetful.server must be an HTTP(S) URL without credentials or query.";

const ROLE_ORDER = {
  foreman: 0,
  [FEATURE_OWNER_ROLE]: 1,
  research: 2,
  implementation: 3,
  review: 4,
};

const PLAN_STATUS_ORDER = {
  active: 0,
  draft: 1,
  completed: 2,
  archived: 3,
};

const AGENT_URGENCY = {
  blocked: 4,
  error: 4,
  working: 3,
  done: 2,
  idle: 1,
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

function clamp(min, value, max) {
  return Math.min(max, Math.max(min, value));
}

export function isUuid(value) {
  return typeof value === "string" && UUID_RE.test(value.trim());
}

function stopMouseDown(el) {
  return el.on_mouse_down("left", (_event, cx) => cx.stop_propagation());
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

export function isLoopbackHost(hostname) {
  let host = String(hostname ?? "").toLowerCase();
  while (host.endsWith(".")) host = host.slice(0, -1);
  if (host === "localhost" || host === "[::1]" || host === "::1") return true;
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

export function restBase(serverUrl) {
  let base = trimTrailingSlashes(validateServerUrl(serverUrl));
  if (base.endsWith("/mcp")) {
    base = trimTrailingSlashes(base.slice(0, -4));
  }
  return base;
}

export function pickTransport(config, machine = null, forceCli = false) {
  if (forceCli || machine || config?.instance !== "server" || !config?.server) {
    return "cli";
  }
  try {
    const parsed = new URL(validateServerUrl(config.server));
    return isLoopbackHost(parsed.hostname) ? "http" : "cli";
  } catch {
    return "cli";
  }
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

function targetSignature(config) {
  const endpoint = config.instance === "local" ? config.database : restBase(config.server);
  return `${config.instance}|${endpoint}|${config.projectId ?? "all"}`;
}

function workspaceKey(active) {
  return `${active.machine ?? ""}|${trimTrailingSlashes(active.workspace)}`;
}

function inferRoleFromArgv(argv) {
  const idx = argv.findIndex(
    (part) => typeof part === "string" && part.endsWith("/launch-role"),
  );
  if (idx < 0) return null;
  for (let i = idx + 1; i < argv.length; i += 1) {
    const token = argv[i];
    if (typeof token === "string" && token && !token.startsWith("-")) return token;
  }
  return null;
}

function inferRole(term, depth) {
  const explicit = term.labels?.["factory.role"];
  if (typeof explicit === "string" && explicit.trim()) return explicit.trim();
  const fromArgv = inferRoleFromArgv(Array.isArray(term.argv) ? term.argv : []);
  if (fromArgv) return fromArgv;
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
  const word = term?.status?.word ?? term?.status?.state;
  if (typeof word === "string" && word) return word;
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

function resolveWorkspaceForTerm(term, allByAddr) {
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
    cur = allByAddr.get(cur.parent);
    depth += 1;
  }
  return null;
}

function groupTerminalsByWorkspace(live, allByAddr, spaceById, allowedWorkspaces) {
  const groups = new Map();
  for (const term of live) {
    const resolved = resolveWorkspaceForTerm(term, allByAddr);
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

function findNearestLiveAncestor(term, liveMembers) {
  const seen = new Set();
  let curParent = term.parent;
  while (curParent && !seen.has(curParent)) {
    if (liveMembers.has(curParent)) return curParent;
    seen.add(curParent);
    curParent = null;
  }
  return null;
}

function continueTreeLine(glyph) {
  if (glyph === "├") return "│";
  if (glyph === "└") return "";
  return glyph;
}

function nextTreeLead(lines, isLast) {
  const branch = isLast ? "└" : "├";
  return [...lines.map(continueTreeLine), branch];
}

function appendFleetNode(term, depth, lines, childrenOf, seen, fleet) {
  if (seen.has(term.address)) return;
  seen.add(term.address);
  fleet.push({
    address: term.address,
    name: term.name || term.template || term.program?.name || term.address,
    role: inferRole(term, depth),
    depth,
    lines,
    isRoot: !term.parent,
    parent: term.parent ?? null,
    cwd: typeof term.cwd === "string" ? term.cwd : "",
    createdMs: Number.isFinite(term.created_ms) ? term.created_ms : null,
    program: term.program ?? null,
    status: readTermStatus(term),
    report: readTermReport(term),
    title: typeof term.title === "string" ? term.title : "",
    focused: Boolean(term.focused),
  });
  const kids = [...(childrenOf.get(term.address) ?? [])].sort(sortWorkspaceTerms);
  for (let idx = 0; idx < kids.length; idx += 1) {
    const last = idx === kids.length - 1;
    const nextLines = depth === 0 ? [last ? "└" : "├"] : nextTreeLead(lines, last);
    appendFleetNode(kids[idx], depth + 1, nextLines, childrenOf, seen, fleet);
  }
}

function resolveLiveParentAddress(term, liveMembers, allByAddr) {
  const direct = findNearestLiveAncestor(term, liveMembers);
  if (direct || !term.parent) return direct;
  let cur = allByAddr.get(term.parent);
  const visited = new Set();
  while (cur && !visited.has(cur.address)) {
    visited.add(cur.address);
    if (liveMembers.has(cur.address)) return cur.address;
    cur = cur.parent ? allByAddr.get(cur.parent) : null;
  }
  return null;
}

function buildSortedFleet(group, allByAddr) {
  const liveMembers = new Map(group.terminals.map((entry) => [entry.term.address, entry.term]));
  const childrenOf = new Map();
  const roots = [];
  for (const { term } of group.terminals) {
    const parentAddr = resolveLiveParentAddress(term, liveMembers, allByAddr);
    if (parentAddr) {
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
    appendFleetNode(root, 0, [], childrenOf, seen, fleet);
  }
  return fleet;
}

export function discoverWorkspaces(
  terminalList = [],
  spaceList = [],
  trustedWorkspaces = null,
) {
  const allValid = (terminalList || []).filter((t) => Boolean(t?.address));
  const allByAddr = new Map(allValid.map((t) => [t.address, t]));
  const live = allValid.filter((t) => t.state !== "finished");
  const spaceById = new Map((spaceList || []).map((s) => [s.id, s]));
  const allowedWorkspaces = normalizeTrustedWorkspaces(trustedWorkspaces);
  const groups = groupTerminalsByWorkspace(live, allByAddr, spaceById, allowedWorkspaces);
  const result = [];
  for (const group of groups.values()) {
    result.push({
      workspace: group.workspace,
      label: group.label,
      machine: group.machine,
      fleet: buildSortedFleet(group, allByAddr),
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

export function worktreeSlug(externalRef) {
  if (typeof externalRef !== "string") return null;
  const colon = externalRef.indexOf(":");
  const body = colon >= 0 ? externalRef.slice(colon + 1) : externalRef;
  const hash = body.lastIndexOf("#");
  if (hash <= 0 || hash === body.length - 1) return null;
  const reference = body.slice(0, hash).trim();
  const key = body.slice(hash + 1).trim();
  if (!reference || !key) return null;
  const safeRef = reference.replaceAll("/", "-");
  const safeKey = key.replaceAll(/[^A-Za-z0-9._-]/g, "-");
  return `${safeRef}-${safeKey}`;
}

export function shortExternalRef(externalRef) {
  if (typeof externalRef !== "string" || !externalRef.trim()) return "";
  const colon = externalRef.indexOf(":");
  const body = (colon >= 0 ? externalRef.slice(colon + 1) : externalRef).trim();
  const slash = body.lastIndexOf("/");
  return slash >= 0 ? body.slice(slash + 1) : body;
}

function extractIssueKey(externalRef) {
  if (typeof externalRef !== "string") return null;
  const hash = externalRef.lastIndexOf("#");
  if (hash < 0 || hash === externalRef.length - 1) return null;
  const key = externalRef.slice(hash + 1).trim();
  return /^\d+$/.test(key) ? key : null;
}

export function sessionPath(workspace, uuid) {
  if (typeof workspace !== "string" || !workspace.trim() || !isUuid(uuid)) return null;
  return `${trimTrailingSlashes(workspace)}/.factory/runtime/herdr/sessions/${uuid.trim()}.json`;
}

export function parseSession(text) {
  if (typeof text !== "string" || !text.trim()) return null;
  try {
    const parsed = JSON.parse(text);
    const tid = typeof parsed?.hc_terminal_id === "string" ? parsed.hc_terminal_id.trim() : "";
    if (!tid) return null;
    const createdMs = Number.isFinite(parsed.hc_created_ms) ? parsed.hc_created_ms : null;
    return { terminal: tid, createdMs };
  } catch {
    return null;
  }
}

function accumulateTask(counts, task) {
  const state = String(task?.state ?? "todo").toLowerCase();
  const bucket = TASK_STATE_BUCKETS[state];
  if (bucket) counts[bucket] += 1;
  if (task?.blocked || state === "blocked") counts.blocked += 1;
  if (Number.isFinite(task?.criteria_met)) counts.criteriaMet += task.criteria_met;
  if (Number.isFinite(task?.criteria_total)) counts.criteriaTotal += task.criteria_total;
  const rawAgent = typeof task?.assigned_agent === "string" ? task.assigned_agent.trim() : "";
  if (rawAgent && !isUuid(rawAgent)) {
    counts.claims.push({ taskId: task.id, title: task.title ?? "", agent: rawAgent });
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
  for (const task of tasks) accumulateTask(counts, task);
  const activeTotal = counts.todo + counts.doing + counts.waiting + counts.done;
  return {
    ...counts,
    activeTotal,
    unmetCriteria: Math.max(0, counts.criteriaTotal - counts.criteriaMet),
  };
}

function isOpenPlan(plan) {
  return plan?.status === "active" || plan?.status === "draft";
}

function isLiveTaskState(state) {
  const s = String(state ?? "").toLowerCase();
  return s === "doing" || s === "in_progress" || s === "waiting";
}

function isNotDoneTaskState(state) {
  const s = String(state ?? "todo").toLowerCase();
  return s !== "done" && s !== "cancelled";
}

function recordPlanIndexEntry(plan, tasks, slugCounts, slugPlan, issuePlans, taskToPlan) {
  const slug = worktreeSlug(plan.external_ref)?.toLowerCase();
  if (slug) {
    slugCounts.set(slug, (slugCounts.get(slug) ?? 0) + 1);
    slugPlan.set(slug, plan.id);
  }
  const issueKey = extractIssueKey(plan.external_ref);
  if (issueKey) {
    if (!issuePlans.has(issueKey)) issuePlans.set(issueKey, []);
    issuePlans.get(issueKey).push(plan.id);
  }
  for (const task of tasks) {
    if (isNotDoneTaskState(task.state)) {
      taskToPlan.set(String(task.id), plan.id);
    }
  }
}

function indexOpenPlans(openPlans, tasksByPlan) {
  const slugCounts = new Map();
  const slugPlan = new Map();
  const issuePlans = new Map();
  const taskToPlan = new Map();
  for (const plan of openPlans) {
    const tasks = tasksByPlan[String(plan.id)] ?? [];
    recordPlanIndexEntry(plan, tasks, slugCounts, slugPlan, issuePlans, taskToPlan);
  }
  for (const [slug, count] of slugCounts.entries()) {
    if (count > 1) slugPlan.delete(slug);
  }
  return { slugPlan, issuePlans, taskToPlan };
}

function resolveSessionMember(rawAgent, sessions, byAddr, byName, machine) {
  if (isUuid(rawAgent)) {
    const sess = sessions?.get(rawAgent.toLowerCase()) ?? sessions?.get(rawAgent);
    if (!sess) return null;
    const qualified = machine ? `${machine}/${sess.terminal}` : sess.terminal;
    const member = byAddr.get(qualified) ?? (!machine ? byAddr.get(sess.terminal) : null);
    if (!member) return null;
    if (
      Number.isFinite(member.createdMs)
      && Number.isFinite(sess.createdMs)
      && member.createdMs !== sess.createdMs
    ) {
      return null;
    }
    return member;
  }
  if (byAddr.has(rawAgent)) return byAddr.get(rawAgent);
  const named = byName.get(rawAgent);
  return named?.length === 1 ? named[0] : null;
}

function recordTaskClaim(planId, task, member, taskAgents, claimsByAddr) {
  taskAgents.set(task.id, {
    address: member.address,
    name: member.name,
    status: member.status,
    program: member.program,
    dim: false,
  });
  if (!claimsByAddr.has(member.address)) claimsByAddr.set(member.address, []);
  claimsByAddr.get(member.address).push({
    planId,
    taskId: task.id,
    live: isLiveTaskState(task.state),
  });
}

function selectSinglePlanClaim(claims) {
  const liveClaims = claims.filter((c) => c.live);
  const chosen = liveClaims.length > 0 ? liveClaims : claims;
  const planIds = new Set(chosen.map((c) => c.planId));
  return planIds.size === 1 ? chosen[0] : null;
}

function readAssignedAgent(task) {
  return typeof task?.assigned_agent === "string" ? task.assigned_agent.trim() : "";
}

function collectPlanTaskClaims({
  planId,
  tasks,
  sessions,
  byAddr,
  byName,
  machine,
  taskAgents,
  claimsByAddr,
}) {
  for (const task of tasks) {
    const raw = readAssignedAgent(task);
    if (!raw) continue;
    const member = resolveSessionMember(raw, sessions, byAddr, byName, machine);
    if (member) recordTaskClaim(planId, task, member, taskAgents, claimsByAddr);
  }
}

function applyClaimLinks(openPlans, tasksByPlan, sessions, byAddr, byName, machine) {
  const links = new Map();
  const taskAgents = new Map();
  const claimsByAddr = new Map();
  for (const plan of openPlans) {
    const tasks = tasksByPlan[String(plan.id)] ?? [];
    collectPlanTaskClaims({
      planId: plan.id,
      tasks,
      sessions,
      byAddr,
      byName,
      machine,
      taskAgents,
      claimsByAddr,
    });
  }
  for (const [address, claims] of claimsByAddr.entries()) {
    const member = byAddr.get(address);
    if (!member || member.isRoot) continue;
    const winning = selectSinglePlanClaim(claims);
    if (!winning) continue;
    links.set(address, {
      planId: winning.planId,
      level: "sure",
      source: "claim",
      taskId: winning.taskId,
    });
  }
  return { links, taskAgents, claimsByAddr };
}

function applyWorktreeLinks(nonRoots, slugPlan, links) {
  for (const member of nonRoots) {
    if (links.has(member.address) || !member.cwd) continue;
    const match = WORKTREE_RE.exec(member.cwd);
    if (!match) continue;
    const planId = slugPlan.get(match[1].toLowerCase());
    if (planId !== undefined) {
      links.set(member.address, { planId, level: "sure", source: "worktree", taskId: null });
    }
  }
}

function propagateUpward(nonRoots, childrenByParent, links) {
  const deepestFirst = [...nonRoots].sort((a, b) => b.depth - a.depth);
  for (const member of deepestFirst) {
    if (links.has(member.address)) continue;
    const kids = childrenByParent.get(member.address) ?? [];
    const linkedKids = kids.filter((k) => links.has(k.address));
    if (linkedKids.length === 0) continue;
    const planIds = new Set(linkedKids.map((k) => links.get(k.address).planId));
    if (planIds.size === 1) {
      const firstKid = linkedKids[0];
      links.set(member.address, {
        planId: links.get(firstKid.address).planId,
        level: "sure",
        source: `via ${firstKid.name}`,
        taskId: null,
      });
    }
  }
}

function propagateDownward(nonRoots, byAddr, links) {
  const topDown = [...nonRoots].sort((a, b) => a.depth - b.depth);
  for (const member of topDown) {
    if (links.has(member.address) || !member.parent) continue;
    const parent = byAddr.get(member.parent);
    if (!parent || parent.isRoot || !links.has(parent.address)) continue;
    const parentLink = links.get(parent.address);
    links.set(member.address, {
      planId: parentLink.planId,
      level: parentLink.level,
      source: `via ${parent.name}`,
      taskId: null,
    });
  }
}

function applyNameGuesses(nonRoots, issuePlans, taskToPlan, links) {
  for (const member of nonRoots) {
    if (links.has(member.address)) continue;
    const nums = String(member.name ?? "").match(/\d+/g) ?? [];
    if (nums.length === 0) continue;
    const candidates = new Set();
    for (const num of nums) {
      if (taskToPlan.has(num)) candidates.add(taskToPlan.get(num));
      const byIssue = issuePlans.get(num);
      if (byIssue?.length === 1) candidates.add(byIssue[0]);
    }
    if (candidates.size === 1) {
      const [planId] = candidates;
      links.set(member.address, { planId, level: "guess", source: "name", taskId: null });
    }
  }
}

function applyTaskHints(nonRoots, tasksByPlan, links, claimsByAddr, taskAgents) {
  for (const member of nonRoots) {
    const link = links.get(member.address);
    if (!link) continue;
    const hasClaimInPlan = (claimsByAddr.get(member.address) ?? []).some(
      (c) => c.planId === link.planId,
    );
    if (hasClaimInPlan) continue;
    const nums = new Set(String(member.name ?? "").match(/\d+/g) ?? []);
    if (nums.size === 0) continue;
    const openTasks = (tasksByPlan[String(link.planId)] ?? []).filter((t) =>
      isNotDoneTaskState(t.state) && nums.has(String(t.id)),
    );
    if (openTasks.length === 1) {
      const task = openTasks[0];
      link.taskId = task.id;
      if (!taskAgents.has(task.id)) {
        taskAgents.set(task.id, {
          address: member.address,
          name: member.name,
          status: member.status,
          program: member.program,
          dim: true,
        });
      }
    }
  }
}

export function correlate({
  fleet = [],
  openPlans = [],
  tasksByPlan = {},
  sessions = new Map(),
  machine = null,
} = {}) {
  const byAddr = new Map(fleet.map((m) => [m.address, m]));
  const byName = new Map();
  const childrenByParent = new Map();
  for (const member of fleet) {
    if (!byName.has(member.name)) byName.set(member.name, []);
    byName.get(member.name).push(member);
    if (member.parent && byAddr.has(member.parent)) {
      if (!childrenByParent.has(member.parent)) childrenByParent.set(member.parent, []);
      childrenByParent.get(member.parent).push(member);
    }
  }
  const nonRoots = fleet.filter((m) => !m.isRoot);
  const { slugPlan, issuePlans, taskToPlan } = indexOpenPlans(openPlans, tasksByPlan);
  const { links, taskAgents, claimsByAddr } = applyClaimLinks(
    openPlans, tasksByPlan, sessions, byAddr, byName, machine,
  );
  applyWorktreeLinks(nonRoots, slugPlan, links);
  propagateUpward(nonRoots, childrenByParent, links);
  propagateDownward(nonRoots, byAddr, links);
  applyNameGuesses(nonRoots, issuePlans, taskToPlan, links);
  propagateDownward(nonRoots, byAddr, links);
  applyTaskHints(nonRoots, tasksByPlan, links, claimsByAddr, taskAgents);
  return { links, taskAgents };
}

function buildPlanAgentTree(members, links) {
  const byAddr = new Map(members.map((m) => [m.address, m]));
  const kidsOf = new Map();
  const roots = [];
  for (const m of members) {
    if (m.parent && byAddr.has(m.parent)) {
      if (!kidsOf.has(m.parent)) kidsOf.set(m.parent, []);
      kidsOf.get(m.parent).push(m);
    } else {
      roots.push(m);
    }
  }
  const out = [];
  const walk = (node, lead) => {
    const link = links.get(node.address);
    out.push({
      ...node,
      treeLines: lead,
      level: link?.level ?? "sure",
      source: link?.source ?? "",
      taskId: link?.taskId ?? null,
    });
    const kids = kidsOf.get(node.address) ?? [];
    for (let i = 0; i < kids.length; i += 1) {
      const last = i === kids.length - 1;
      walk(kids[i], nextTreeLead(lead, last));
    }
  };
  for (const r of roots) walk(r, []);
  return out;
}

function sortPlans(plans) {
  return [...plans].sort((a, b) => {
    const sa = PLAN_STATUS_ORDER[a?.status] ?? 9;
    const sb = PLAN_STATUS_ORDER[b?.status] ?? 9;
    return sa - sb || (Number(b?.id) || 0) - (Number(a?.id) || 0);
  });
}

function buildSegments(tasks, fallbackCount = 0) {
  const active = tasks.filter((t) => String(t?.state ?? "").toLowerCase() !== "cancelled");
  if (active.length === 0) {
    const total = Math.min(24, Math.max(0, Number(fallbackCount) || 0));
    return Array.from({ length: total }, () => "todo");
  }
  const buckets = { done: 0, doing: 0, waiting: 0, todo: 0 };
  for (const task of active) {
    const bucket = TASK_STATE_BUCKETS[String(task?.state ?? "todo").toLowerCase()] ?? "todo";
    if (bucket in buckets) buckets[bucket] += 1;
  }
  const ordered = [
    ...Array.from({ length: buckets.done }, () => "done"),
    ...Array.from({ length: buckets.doing }, () => "doing"),
    ...Array.from({ length: buckets.waiting }, () => "waiting"),
    ...Array.from({ length: buckets.todo }, () => "todo"),
  ];
  return ordered.slice(0, 32);
}

function pickDefaultOpenPlanId(visiblePlans, agentsByPlan) {
  const open = visiblePlans.filter(isOpenPlan);
  const candidates = open.length > 0 ? open : visiblePlans;
  if (candidates.length === 0) return 0;
  const withBlocked = candidates.find((p) =>
    (agentsByPlan.get(p.id) ?? []).some((a) => a.status === "blocked" || a.status === "error"),
  );
  if (withBlocked) return withBlocked.id;
  const withWorking = candidates.find((p) =>
    (agentsByPlan.get(p.id) ?? []).some((a) => a.status === "working"),
  );
  if (withWorking) return withWorking.id;
  return candidates[0].id;
}

export function buildBoard({
  plans = [],
  tasksByPlan = {},
  fleet = [],
  sessions = new Map(),
  machine = null,
  showAll = false,
  requestedOpenPlanId = undefined,
  wide = true,
} = {}) {
  const sorted = sortPlans(plans);
  const openPlans = sorted.filter(isOpenPlan);
  const visiblePlans = showAll ? sorted : openPlans;
  const { links, taskAgents } = correlate({
    fleet,
    openPlans,
    tasksByPlan,
    sessions,
    machine,
  });

  const rawByPlan = new Map();
  const stripAgents = [];
  for (const member of fleet) {
    const link = links.get(member.address);
    if (link) {
      if (!rawByPlan.has(link.planId)) rawByPlan.set(link.planId, []);
      rawByPlan.get(link.planId).push(member);
    } else {
      stripAgents.push(member);
    }
  }

  const agentsByPlan = new Map();
  for (const [planId, members] of rawByPlan.entries()) {
    agentsByPlan.set(planId, buildPlanAgentTree(members, links));
  }

  let openPlanId;
  if (requestedOpenPlanId === 0 && !wide) {
    openPlanId = 0;
  } else if (
    requestedOpenPlanId
    && visiblePlans.some((p) => p.id === requestedOpenPlanId)
  ) {
    openPlanId = requestedOpenPlanId;
  } else {
    openPlanId = pickDefaultOpenPlanId(visiblePlans, agentsByPlan);
  }

  const planModels = visiblePlans.map((plan) => {
    const hasLoadedTasks = Object.hasOwn(tasksByPlan, String(plan.id));
    const tasks = tasksByPlan[String(plan.id)] ?? [];
    const summary = summarizeTasks(tasks);
    const planAgents = agentsByPlan.get(plan.id) ?? [];
    const nowTasks = [];
    const nextTasks = [];
    const doneTasks = [];
    for (const task of tasks) {
      const bucket = TASK_STATE_BUCKETS[String(task?.state ?? "todo").toLowerCase()] ?? "todo";
      const enriched = {
        ...task,
        bucket,
        queued: Boolean(task?.blocked) && bucket === "todo",
        liveAgent: taskAgents.get(task.id) ?? null,
        nonUuidClaim:
          typeof task?.assigned_agent === "string"
          && task.assigned_agent.trim()
          && !isUuid(task.assigned_agent)
            ? task.assigned_agent.trim()
            : null,
      };
      if (bucket === "doing" || bucket === "waiting") nowTasks.push(enriched);
      else if (bucket === "done" || bucket === "cancelled") doneTasks.push(enriched);
      else nextTasks.push(enriched);
    }
    const attention = planAgents.some(
      (a) => a.status === "blocked" || a.status === "error",
    );
    const totalCount = hasLoadedTasks
      ? summary.activeTotal
      : Math.max(0, Number(plan.task_count) || 0);
    return {
      plan,
      isOpenStatus: isOpenPlan(plan),
      hasLoadedTasks,
      summary,
      totalCount,
      segments: buildSegments(tasks, plan.task_count),
      agents: planAgents,
      nowTasks,
      nextTasks,
      doneTasks,
      attention,
      shortRef: shortExternalRef(plan.external_ref),
    };
  });

  return {
    openCount: openPlans.length,
    allCount: sorted.length,
    openPlanId,
    plans: planModels,
    selectedPlan: planModels.find((m) => m.plan.id === openPlanId) ?? null,
    stripAgents,
  };
}

export function tickAction(now, {
  hidden = false,
  loading = false,
  loadStartedAt = 0,
  lastFetchAt = 0,
  transport = "cli",
} = {}) {
  if (hidden) return "skip";
  if (loading) {
    return now - loadStartedAt > LOAD_TIMEOUT_MS ? "abandon" : "skip";
  }
  const interval = transport === "http" ? HTTP_REFRESH_MS : CLI_REFRESH_MS;
  if (!lastFetchAt || now - lastFetchAt >= interval) return "refresh";
  return "repaint";
}

export function formatFreshness(now, fetchedAt) {
  if (!fetchedAt || now <= fetchedAt) return "just now";
  const sec = Math.floor((now - fetchedAt) / 1000);
  if (sec < 5) return "just now";
  if (sec < 60) return `${sec}s`;
  const min = Math.floor(sec / 60);
  if (min < 60) return `${min}m`;
  return `${Math.floor(min / 60)}h`;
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

function resolveActiveTabId(focusInfo, spaceList) {
  if (focusInfo?.tab) return focusInfo.tab;
  const activeSpace = (spaceList || []).find((s) => s?.active);
  return activeSpace?.tabs?.find((tb) => tb?.active)?.id ?? null;
}

function findSplitTargetPane(focusInfo, activeTabId, paneList) {
  if (focusInfo?.pane) return focusInfo.pane;
  if (!activeTabId) return null;
  const tabPanes = paneList.filter((p) => p.tab === activeTabId && p.mod !== MOD_NAME);
  return tabPanes.find((p) => p.focused)?.pane ?? tabPanes[0]?.pane ?? null;
}

export function dockModRight({
  overlayId = null,
  focusInfo = focused(),
  paneList = panes(),
  spaceList = spaces(),
} = {}) {
  const activeTabId = resolveActiveTabId(focusInfo, spaceList);
  const existing = activeTabId
    ? paneList.find((p) => p.tab === activeTabId && p.mod === MOD_NAME)
    : null;
  if (existing) {
    run("pane.focus", { pane: existing.pane });
  } else {
    const targetPane = findSplitTargetPane(focusInfo, activeTabId, paneList);
    if (targetPane) {
      run("pane.split", { direction: "right", pane: targetPane, mod: MOD_NAME });
    } else {
      run("tab.new", { name: "Plans", mod: MOD_NAME });
    }
  }
  if (overlayId) closeOverlay(overlayId);
  return null;
}

export function openModInTab({
  overlayId = null,
  paneList = panes(),
  spaceList = spaces(),
} = {}) {
  const activeSpace = (spaceList || []).find((s) => s?.active);
  const dedicatedTab = activeSpace?.tabs?.find(
    (tb) =>
      paneList.some((p) => p.tab === tb.id && p.mod === MOD_NAME)
      && !paneList.some((p) => p.tab === tb.id && p.terminal),
  );
  if (dedicatedTab) {
    run("tab.select", { id: dedicatedTab.id });
  } else {
    run("tab.new", { name: "Plans", mod: MOD_NAME });
  }
  if (overlayId) closeOverlay(overlayId);
  return null;
}

export function floatModWindow({
  focusInfo = focused(),
  paneList = panes(),
  spaceList = spaces(),
} = {}) {
  const activeSpace = (spaceList || []).find((s) => s?.active);
  const activeTabId = resolveActiveTabId(focusInfo, spaceList);
  const tabPanes = activeTabId ? paneList.filter((p) => p.tab === activeTabId) : [];
  const dockedPane =
    tabPanes.find((p) => p.mod === MOD_NAME && p.focused)
    ?? tabPanes.find((p) => p.mod === MOD_NAME)
    ?? null;
  const canClosePane =
    Boolean(dockedPane)
    && (tabPanes.length > 1 || (activeSpace?.tabs?.length ?? 0) > 1);
  if (canClosePane) {
    run("pane.close", { pane: dockedPane.pane });
  }
  return run("mod.open", { name: MOD_NAME });
}

function readStorageJson(key, fallback) {
  try {
    if (typeof localStorage === "undefined" || !localStorage) return fallback;
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function writeStorageJson(key, value) {
  try {
    if (typeof localStorage === "undefined" || !localStorage) return;
    localStorage.setItem(key, JSON.stringify(value));
  } catch {
    // Ignore storage quota or check-mode restrictions.
  }
}

async function runPool(items, limit, worker) {
  let cursor = 0;
  const runners = Array.from({ length: Math.min(limit, items.length) }, async () => {
    while (cursor < items.length) {
      const index = cursor;
      cursor += 1;
      await worker(items[index], index);
    }
  });
  await Promise.all(runners);
}

function programIcon(program, size, color) {
  if (!program?.icon) return null;
  if (program.tint) {
    return svg(program.icon).size(size).flex_none().text_color(color);
  }
  return image(program.icon).w(size).h(size).flex_none();
}

function planStatusColor(t, status) {
  if (status === "active") return t.working ?? t.accent;
  if (status === "completed") return t.done ?? t.muted;
  return t.idle ?? t.dim;
}

function alertStatusColor(t, status) {
  if (status === "error") return t.error ?? t.blocked ?? t.accent;
  return t.blocked ?? t.accent;
}

function planRowBorderColor(t, attention, selected) {
  if (attention) return t.blocked ?? t.accent;
  if (selected) return t.input ?? t.border;
  return t.border;
}

function agentNameColor(t, guessed, isFocused) {
  if (guessed) return t.dim;
  if (isFocused) return t.foreground;
  return t.muted;
}

function taskTitleColor(t, task) {
  if (task.bucket === "done" || task.bucket === "cancelled") return t.muted;
  if (task.queued) return t.dim;
  return t.foreground;
}

function formatFilterLabel(showAllPlans, boardModel) {
  if (!boardModel) return showAllPlans ? "All" : "Open";
  return showAllPlans ? `All ${boardModel.allCount}` : `Open ${boardModel.openCount}`;
}

function segmentColor(t, kind) {
  if (kind === "done") return t.done ?? t.accent;
  if (kind === "doing") return t.working ?? t.accent;
  if (kind === "waiting") return t.blocked ?? t.accent;
  return t.border;
}

export default class ForgetfulFactoryMod extends View {
  init(_props, cx) {
    this.width = null;
    this.selectedWorkspace = null;
    this.showAllPlans = Boolean(readStorageJson("forgetful.showAll", false));
    const savedOpen = readStorageJson("forgetful.openPlan", {});
    this.openPlanByWs =
      savedOpen && typeof savedOpen === "object" && !Array.isArray(savedOpen) ? savedOpen : {};
    this.expanded = new Set();
    this.stripExpanded = false;
    this.board = null;
    this.activeConfig = null;
    this.pendingPlans = new Set();
    this.loading = false;
    this.silent = false;
    this.loadStartedAt = 0;
    this.lastFetchAt = 0;
    this.requestSeq = 0;
    this.error = null;
    this.transport = "cli";
    this.connectionSummary = null;
    this.wasHidden = false;
    this.forceCli = new Set();
    this.sessionsByWs = new Map();
    this.exeByWs = new Map();
    if (checking()) return;
    cx.timer.every(TICK_MS, (timerCx) => this.onTick(timerCx));
    this.refresh(cx, { manual: false });
  }

  isWide() {
    if (Number.isFinite(this.width) && this.width > 0) {
      const zoom = Number(settings()?.zoom) || 1;
      return this.width / zoom >= WIDE_MIN_PX;
    }
    return Boolean(props()?.overlay);
  }

  logicalWidth() {
    if (Number.isFinite(this.width) && this.width > 0) {
      const zoom = Number(settings()?.zoom) || 1;
      return this.width / zoom;
    }
    return props()?.overlay ? 820 : 380;
  }

  onTick(cx) {
    const now = Date.now();
    const hidden = appWindow()?.visible === false;
    if (hidden) {
      this.wasHidden = true;
      return;
    }
    const action = tickAction(now, {
      hidden,
      loading: this.loading,
      loadStartedAt: this.loadStartedAt,
      lastFetchAt: this.lastFetchAt,
      transport: this.transport,
    });
    if (action === "abandon") {
      this.requestSeq += 1;
      this.loading = false;
      this.silent = false;
      if (this.board?.key) this.forceCli.add(this.board.key);
      this.error = "Forgetful refresh timed out after 20s.";
      cx.notify();
    } else if (action === "refresh") {
      this.refresh(cx, { manual: false, timer: true });
    } else if (action === "repaint" && this.board) {
      cx.notify();
    }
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

  loadCachedBoard(wsKey) {
    const cached = readStorageJson(`${CACHE_PREFIX}${wsKey}`, null);
    if (
      !cached
      || cached.key !== wsKey
      || typeof cached.target !== "string"
      || !Array.isArray(cached.plans)
      || !cached.tasksByPlan
      || typeof cached.tasksByPlan !== "object"
    ) {
      return null;
    }
    return cached;
  }

  saveCachedBoard(board) {
    if (!board?.key) return;
    writeStorageJson(`${CACHE_PREFIX}${board.key}`, {
      key: board.key,
      target: board.target,
      plans: board.plans,
      tasksByPlan: board.tasksByPlan,
      fetchedAt: board.fetchedAt,
    });
  }

  sessionsForWorkspace(wsKey) {
    if (!this.sessionsByWs.has(wsKey)) {
      this.sessionsByWs.set(wsKey, new Map());
    }
    return this.sessionsByWs.get(wsKey);
  }

  async resolveExecutable(workspace, config, machine, wsKey) {
    const memoKey = `${wsKey}|${config.executable ?? ""}`;
    if (this.exeByWs.has(memoKey)) return this.exeByWs.get(memoKey);
    const configured = resolveExecutablePath(
      workspace,
      config.executable,
      machine ? "" : home(),
    );
    if (config.executable && config.executable !== FORGETFUL_BIN) {
      this.exeByWs.set(memoKey, configured);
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
      if (probe.code === 0) {
        this.exeByWs.set(memoKey, bundled);
        return bundled;
      }
    } catch {
      // Fall back to configured executable on PATH.
    }
    this.exeByWs.set(memoKey, configured);
    return configured;
  }

  async runForgetfulCli(workspace, config, machine, exe, toolName, toolArgs) {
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

  async fetchHttpJson(url) {
    if (typeof fetch !== "function") {
      throw new TypeError("HTTP fetch unavailable.");
    }
    const response = await fetch(url, {
      method: "GET",
      headers: { Accept: "application/json" },
    });
    if (response?.url && !isLoopbackHost(new URL(response.url).hostname)) {
      throw new Error("Refusing non-loopback redirect.");
    }
    if (!response?.ok) {
      throw new Error(`HTTP ${response?.status ?? "error"}`);
    }
    const data = await response.json();
    if (!data || typeof data !== "object") {
      throw new Error("Invalid JSON response.");
    }
    return data;
  }

  async fetchPlansHttp(config) {
    const base = restBase(config.server);
    const query = Number.isInteger(config.projectId) && config.projectId > 0
      ? `?project_id=${config.projectId}`
      : "";
    const data = await this.fetchHttpJson(`${base}/api/v1/plans${query}`);
    if (!Array.isArray(data.plans)) throw new Error("Missing plans array.");
    return config.projectId
      ? data.plans.filter((p) => p.project_id === config.projectId)
      : data.plans;
  }

  async fetchPlanTasksHttp(config, planId) {
    if (!Number.isInteger(planId) || planId <= 0) {
      throw new Error("Invalid plan_id.");
    }
    const base = restBase(config.server);
    const data = await this.fetchHttpJson(`${base}/api/v1/tasks?plan_id=${planId}`);
    if (!Array.isArray(data.tasks)) throw new Error("Missing tasks array.");
    return data.tasks;
  }

  async resolveClaimSessions(active, wsKey, tasksByPlan) {
    const sessionMap = this.sessionsForWorkspace(wsKey);
    const missing = new Set();
    for (const tasks of Object.values(tasksByPlan)) {
      for (const task of tasks ?? []) {
        const raw = typeof task?.assigned_agent === "string" ? task.assigned_agent.trim() : "";
        if (isUuid(raw) && !sessionMap.has(raw.toLowerCase())) {
          missing.add(raw.toLowerCase());
        }
      }
    }
    if (missing.size === 0) return;
    await runPool([...missing], CLI_POOL_CONCURRENCY, async (uuid) => {
      const filePath = sessionPath(active.workspace, uuid);
      if (!filePath) return;
      try {
        const content = await readTextFile(filePath, { on: active.machine });
        sessionMap.set(uuid, content === null ? null : parseSession(content));
      } catch {
        // Do not cache transient file-read errors.
      }
    });
  }

  async fetchViaHttp(active, wsKey, config, target, seq, spawnCx) {
    const plans = await this.fetchPlansHttp(config);
    if (seq !== this.requestSeq) return;
    const prevTasks = this.board?.key === wsKey ? { ...this.board.tasksByPlan } : {};
    const openPlans = plans.filter(isOpenPlan);
    await Promise.all(
      openPlans.map(async (plan) => {
        const tasks = await this.fetchPlanTasksHttp(config, plan.id);
        prevTasks[String(plan.id)] = tasks;
      }),
    );
    if (seq !== this.requestSeq) return;
    await this.resolveClaimSessions(active, wsKey, prevTasks);
    if (seq !== this.requestSeq) return;
    const now = Date.now();
    this.board = { key: wsKey, target, plans, tasksByPlan: prevTasks, fetchedAt: now };
    this.lastFetchAt = now;
    this.pendingPlans.clear();
    this.error = null;
    this.saveCachedBoard(this.board);
    spawnCx.notify();
  }

  async fetchViaCli(active, wsKey, config, target, seq, spawnCx) {
    const exe = await this.resolveExecutable(active.workspace, config, active.machine, wsKey);
    if (seq !== this.requestSeq) return;
    const listArgs = config.projectId ? { project_id: config.projectId } : {};
    const listData = await this.runForgetfulCli(
      active.workspace, config, active.machine, exe, "list_plans", listArgs,
    );
    if (seq !== this.requestSeq) return;
    const rawPlans = Array.isArray(listData.plans) ? listData.plans : [];
    const plans = config.projectId
      ? rawPlans.filter((p) => p.project_id === config.projectId)
      : rawPlans;
    const tasksByPlan = this.board?.key === wsKey ? { ...this.board.tasksByPlan } : {};
    const openPlans = plans.filter(isOpenPlan);
    this.pendingPlans = new Set(openPlans.map((p) => p.id));
    this.board = {
      key: wsKey,
      target,
      plans,
      tasksByPlan,
      fetchedAt: Date.now(),
    };
    spawnCx.notify();

    let taskError = null;
    await runPool(openPlans, CLI_POOL_CONCURRENCY, async (plan) => {
      if (seq !== this.requestSeq) return;
      try {
        const reply = await this.runForgetfulCli(
          active.workspace, config, active.machine, exe,
          "query_tasks", { plan_id: plan.id },
        );
        if (seq !== this.requestSeq) return;
        tasksByPlan[String(plan.id)] = Array.isArray(reply?.tasks) ? reply.tasks : [];
      } catch (err) {
        taskError = err instanceof Error ? err.message : String(err);
      } finally {
        this.pendingPlans.delete(plan.id);
        if (seq === this.requestSeq && this.board?.key === wsKey) {
          this.board = { ...this.board, tasksByPlan: { ...tasksByPlan }, fetchedAt: Date.now() };
          spawnCx.notify();
        }
      }
    });
    if (seq !== this.requestSeq) return;
    await this.resolveClaimSessions(active, wsKey, tasksByPlan);
    if (seq !== this.requestSeq) return;
    const now = Date.now();
    this.board = { key: wsKey, target, plans, tasksByPlan: { ...tasksByPlan }, fetchedAt: now };
    this.lastFetchAt = now;
    this.error = taskError;
    this.saveCachedBoard(this.board);
    spawnCx.notify();
  }

  async loadSinglePlanTasks(active, planId, cx) {
    if (!this.board || !this.activeConfig || this.pendingPlans.has(planId)) return;
    const wsKey = workspaceKey(active);
    if (this.board.key !== wsKey) return;
    this.pendingPlans.add(planId);
    cx.notify();
    cx.spawn(async (spawnCx) => {
      try {
        const config = this.activeConfig;
        let tasks;
        if (pickTransport(config, active.machine, this.forceCli.has(wsKey)) === "http") {
          try {
            tasks = await this.fetchPlanTasksHttp(config, planId);
          } catch {
            this.forceCli.add(wsKey);
          }
        }
        if (!tasks) {
          const exe = await this.resolveExecutable(active.workspace, config, active.machine, wsKey);
          const reply = await this.runForgetfulCli(
            active.workspace, config, active.machine, exe, "query_tasks", { plan_id: planId },
          );
          tasks = Array.isArray(reply?.tasks) ? reply.tasks : [];
        }
        if (this.board?.key === wsKey) {
          const nextTasks = { ...this.board.tasksByPlan, [String(planId)]: tasks };
          await this.resolveClaimSessions(active, wsKey, { [String(planId)]: tasks });
          this.board = { ...this.board, tasksByPlan: nextTasks };
          this.saveCachedBoard(this.board);
        }
      } catch (err) {
        this.error = err instanceof Error ? err.message : String(err);
      } finally {
        this.pendingPlans.delete(planId);
        spawnCx.notify();
      }
    });
  }

  async loadWorkspaceState(active, wsKey, seq, spawnCx) {
    const tomlPath = `${trimTrailingSlashes(active.workspace)}/.factory/factory.toml`;
    const tomlText = await readTextFile(tomlPath, { on: active.machine });
    if (tomlText === null) {
      throw new Error(`Missing configuration file: ${tomlPath}`);
    }
    const config = parseForgetfulToml(tomlText);
    if (seq !== this.requestSeq) return;
    this.activeConfig = config;
    const target = targetSignature(config);
    if (this.board && (this.board.key !== wsKey || this.board.target !== target)) {
      this.board = null;
    }
    const mode = config.instance === "local" ? "local" : "server";
    this.connectionSummary = `${mode} · project ${config.projectId ?? "all"}`;
    const chosen = pickTransport(config, active.machine, this.forceCli.has(wsKey));
    this.transport = chosen;
    if (chosen === "http") {
      try {
        await this.fetchViaHttp(active, wsKey, config, target, seq, spawnCx);
        return;
      } catch {
        if (seq !== this.requestSeq) return;
        this.forceCli.add(wsKey);
        this.transport = "cli";
        this.silent = false;
        spawnCx.notify();
      }
    }
    await this.fetchViaCli(active, wsKey, config, target, seq, spawnCx);
  }

  refresh(cx, { manual = true, timer = false } = {}) {
    const workspaces = discoverWorkspaces(
      terminals(), spaces(), props()?.trustedWorkspaces,
    );
    const active = this.activeWorkspace(workspaces);
    const seq = ++this.requestSeq;
    if (!active) {
      this.loading = false;
      this.silent = false;
      this.error = null;
      this.board = null;
      this.connectionSummary = null;
      this.pendingPlans.clear();
      cx.notify();
      return;
    }
    const wsKey = workspaceKey(active);
    this.selectedWorkspace = active.workspace;
    if (manual) {
      this.forceCli.delete(wsKey);
      this.sessionsByWs.delete(wsKey);
    }
    if (this.board?.key !== wsKey) {
      this.board = this.loadCachedBoard(wsKey);
      this.pendingPlans.clear();
      this.error = null;
    }
    this.loading = true;
    this.loadStartedAt = Date.now();
    this.silent = Boolean(timer && this.transport === "http" && this.board);
    if (manual) this.error = null;
    cx.notify();

    cx.spawn(async (spawnCx) => {
      try {
        await this.loadWorkspaceState(active, wsKey, seq, spawnCx);
      } catch (err) {
        if (seq === this.requestSeq) {
          this.error = err instanceof Error ? err.message : String(err);
        }
      } finally {
        if (seq === this.requestSeq) {
          this.loading = false;
          this.silent = false;
          spawnCx.notify();
        }
      }
    });
  }

  selectPlan(active, wsKey, planModel, wide, cx) {
    const currentId = this.openPlanByWs[wsKey];
    const nextId = !wide && currentId === planModel.plan.id ? 0 : planModel.plan.id;
    this.openPlanByWs = { ...this.openPlanByWs, [wsKey]: nextId };
    writeStorageJson("forgetful.openPlan", this.openPlanByWs);
    if (nextId && !planModel.hasLoadedTasks) {
      this.loadSinglePlanTasks(active, nextId, cx);
    } else {
      cx.notify();
    }
  }

  toggleExpanded(key, cx) {
    if (this.expanded.has(key)) this.expanded.delete(key);
    else this.expanded.add(key);
    cx.notify();
  }

  renderSpinner(t, id, size = 12, color = null) {
    return div()
      .id(id)
      .flex_none()
      .flex()
      .items_center()
      .justify_center()
      .child(
        svg(SPINNER_SVG)
          .size(size)
          .flex_none()
          .text_color(color ?? t.working ?? t.accent)
          .spin(900),
      );
  }

  renderAgentStatus(t, status, spinnerId, compact = false) {
    if (status === "working") {
      return this.renderSpinner(t, spinnerId, 12, t.working ?? t.accent);
    }
    if (status === "blocked" || status === "error") {
      const color = alertStatusColor(t, status);
      if (compact) {
        return div()
          .size(14)
          .flex_none()
          .rounded(4)
          .bg(`${color}26`)
          .text_size(10)
          .font_bold()
          .text_color(color)
          .flex()
          .items_center()
          .justify_center()
          .child("!");
      }
      const label = status === "error" ? "Error" : "Needs you";
      return div()
        .flex_none()
        .px(6)
        .h(18)
        .rounded(5)
        .bg(`${color}26`)
        .text_size(10.5)
        .font_semibold()
        .text_color(color)
        .flex()
        .items_center()
        .child(label);
    }
    if (status === "done") {
      return div().size(7).mx(2).flex_none().rounded(4).bg(t.done ?? t.accent);
    }
    return div().size(7).mx(2).flex_none().rounded(4).border(1.5).border_color(t.idle ?? t.dim);
  }

  renderTaskGlyph(t, task, planId) {
    if (task.bucket === "done") {
      return svg(CHECK_SVG).size(12).flex_none().text_color(t.done ?? t.muted);
    }
    if (task.bucket === "cancelled") {
      return div().size(7).mx(2).flex_none().rounded(4).bg(t.dim);
    }
    if (task.bucket === "waiting") {
      const color = t.blocked ?? t.accent;
      return div()
        .size(14)
        .flex_none()
        .rounded(4)
        .bg(`${color}26`)
        .text_size(10)
        .font_bold()
        .text_color(color)
        .flex()
        .items_center()
        .justify_center()
        .child("!");
    }
    if (task.bucket === "doing") {
      if (task.liveAgent?.status === "working") {
        return this.renderSpinner(t, `task-spin-${planId}-${task.id}`, 12, t.working ?? t.accent);
      }
      return div().size(7).mx(2).flex_none().rounded(4).bg(t.working ?? t.accent);
    }
    const ringColor = task.queued ? `${t.dim}66` : (t.idle ?? t.dim);
    return div().size(7).mx(2).flex_none().rounded(4).border(1.5).border_color(ringColor);
  }

  renderBadge(t, text, color) {
    return div()
      .flex_none()
      .px(6)
      .py(1.5)
      .rounded(5)
      .bg(`${color}22`)
      .text_size(10.5)
      .font_semibold()
      .text_color(color)
      .child(text);
  }

  renderSegmentBar(t, segments, height = 4, pulsing = false) {
    const bar = h_flex()
      .w_full()
      .h(height)
      .gap(2)
      .rounded(2)
      .overflow_hidden();
    if (segments.length === 0) {
      bar.bg(t.border);
    } else {
      bar.children(
        segments.map((kind) =>
          div().flex_1().h(height).rounded(1.5).bg(segmentColor(t, kind)),
        ),
      );
    }
    return pulsing
      ? bar.loop("opacity", { from: 0.35, to: 0.95, period: 1000 })
      : bar;
  }

  renderHeaderIconButton(t, id, iconPath, label, onClick) {
    return stopMouseDown(
      div()
        .id(id)
        .size(26)
        .rounded(6)
        .cursor_pointer()
        .flex()
        .items_center()
        .justify_center()
        .text_color(t.muted)
        .accessibility_label(label)
        .tooltip(label)
        .hover((s) => s.bg(t.hover).text_color(t.foreground))
        .on_click(onClick)
        .child(svg(iconPath).size(13).text_color(t.muted)),
    );
  }

  renderHeader(t, active, boardModel, overlayId, wide) {
    const showSpinner = this.loading && !this.silent;
    const title = active ? active.label : "Forgetful Plans & Fleet";
    const filterLabel = formatFilterLabel(this.showAllPlans, boardModel);
    const freshness = this.board?.fetchedAt
      ? formatFreshness(Date.now(), this.board.fetchedAt)
      : "";

    return h_flex()
      .h(44)
      .px(12)
      .gap(8)
      .flex_none()
      .items_center()
      .justify_between()
      .bg(t.chrome)
      .border_b(1)
      .border_color(t.border)
      .child(
        h_flex()
          .flex_1()
          .min_w(0)
          .gap(8)
          .items_center()
          .child(
            div()
              .min_w(0)
              .truncate()
              .font_semibold()
              .text_size(13.5)
              .text_color(t.foreground)
              .child(title),
          )
          .when(wide && Boolean(this.connectionSummary), (el) =>
            el.child(
              div()
                .flex_none()
                .text_size(11)
                .text_color(t.dim)
                .child(this.connectionSummary),
            ),
          ),
      )
      .child(
        h_flex()
          .flex_none()
          .gap(6)
          .items_center()
          .when(showSpinner, (el) =>
            el.child(this.renderSpinner(t, "header-spinner", 12, t.working ?? t.accent)),
          )
          .when(!showSpinner && wide && Boolean(freshness), (el) =>
            el.child(div().text_size(11).text_color(t.dim).child(freshness)),
          )
          .child(
            stopMouseDown(
              div()
                .id("filter-toggle")
                .px(8)
                .py(4)
                .rounded(6)
                .bg(this.showAllPlans ? t.selected : t.raised)
                .cursor_pointer()
                .text_size(11.5)
                .text_color(this.showAllPlans ? t.foreground : t.muted)
                .hover((s) => s.bg(t.hover).text_color(t.foreground))
                .on_click((_e, clickCx) => {
                  this.showAllPlans = !this.showAllPlans;
                  writeStorageJson("forgetful.showAll", this.showAllPlans);
                  clickCx.notify();
                })
                .child(filterLabel),
            ),
          )
          .child(
            stopMouseDown(
              div()
                .id("refresh-btn")
                .w(58)
                .py(4)
                .rounded(6)
                .bg(t.raised)
                .cursor_pointer()
                .text_size(11.5)
                .text_color(t.foreground)
                .flex()
                .items_center()
                .justify_center()
                .hover((s) => s.bg(t.hover))
                .on_click((_e, clickCx) => this.refresh(clickCx, { manual: true }))
                .child("Refresh"),
            ),
          )
          .when(Boolean(overlayId), (el) =>
            el
              .child(
                this.renderHeaderIconButton(
                  t,
                  "dock-right-btn",
                  PANEL_RIGHT_SVG,
                  "Dock as right split pane",
                  () => dockModRight({ overlayId }),
                ),
              )
              .child(
                this.renderHeaderIconButton(
                  t,
                  "open-tab-btn",
                  TAB_LAYERS_SVG,
                  "Open in full tab",
                  () => openModInTab({ overlayId }),
                ),
              )
              .child(
                this.renderHeaderIconButton(
                  t,
                  "close-overlay-btn",
                  CLOSE_SVG,
                  "Close window",
                  () => closeOverlay(overlayId),
                ),
              ),
          )
          .when(!overlayId, (el) =>
            el.child(
              this.renderHeaderIconButton(
                t,
                "float-window-btn",
                FLOAT_WINDOW_SVG,
                "Pop out to floating window",
                () => floatModWindow(),
              ),
            ),
          ),
      );
  }

  renderWorkspaceTabs(t, workspaces, active) {
    return stopMouseDown(
      h_flex()
        .px(12)
        .py(6)
        .gap(6)
        .flex_none()
        .bg(t.chrome)
        .border_b(1)
        .border_color(t.border)
        .children(
          workspaces.map((ws, index) => {
            const selected = active?.workspace === ws.workspace;
            return div()
              .id(`ws-${index}`)
              .px(8)
              .py(3.5)
              .rounded(6)
              .cursor_pointer()
              .text_size(11.5)
              .bg(selected ? t.selected : t.raised)
              .text_color(selected ? t.foreground : t.muted)
              .hover((s) => s.bg(t.hover))
              .on_click((_e, clickCx) => {
                this.selectedWorkspace = ws.workspace;
                this.refresh(clickCx, { manual: false });
              })
              .child(ws.label);
          }),
        ),
    );
  }

  renderErrorStrip(t) {
    return stopMouseDown(
      h_flex()
        .px(12)
        .py(6)
        .gap(8)
        .flex_none()
        .items_center()
        .justify_between()
        .bg(`${t.blocked ?? t.accent}18`)
        .border_b(1)
        .border_color(t.blocked ?? t.border)
        .child(
          div()
            .flex_1()
            .min_w(0)
            .truncate()
            .text_size(11.5)
            .text_color(t.blocked ?? t.foreground)
            .child(this.error),
        )
        .child(
          div()
            .id("error-retry")
            .flex_none()
            .px(8)
            .py(2.5)
            .rounded(5)
            .bg(t.raised)
            .cursor_pointer()
            .text_size(11)
            .text_color(t.foreground)
            .hover((s) => s.bg(t.hover))
            .on_click((_e, clickCx) => this.refresh(clickCx, { manual: true }))
            .child("Retry"),
        ),
    );
  }

  renderLoadingSkeleton(t) {
    const label = this.connectionSummary
      ? `Loading plans (${this.connectionSummary})…`
      : "Loading Forgetful plans…";
    return v_flex()
      .p(14)
      .gap(10)
      .child(
        h_flex()
          .gap(8)
          .items_center()
          .child(this.renderSpinner(t, "skeleton-spinner", 15, t.working ?? t.accent))
          .child(div().text_size(12.5).text_color(t.muted).child(label)),
      )
      .children(
        [0, 1, 2].map((idx) =>
          v_flex()
            .id(`skeleton-card-${idx}`)
            .p(10)
            .gap(8)
            .rounded(8)
            .bg(t.raised)
            .border(1)
            .border_color(t.border)
            .loop("opacity", { from: 0.38, to: 0.92, period: 1100 })
            .child(div().h(12).w(idx === 1 ? 180 : 220).rounded(4).bg(t.border))
            .child(div().h(4).w_full().rounded(2).bg(t.border)),
        ),
      );
  }

  renderPlanListGlyphs(t, planId, planAgents) {
    if (planAgents.length === 0) return null;
    const sorted = [...planAgents].sort(
      (a, b) => (AGENT_URGENCY[b.status] ?? 0) - (AGENT_URGENCY[a.status] ?? 0),
    );
    const shown = sorted.slice(0, 3);
    const extra = sorted.length - shown.length;
    return h_flex()
      .flex_none()
      .gap(3)
      .items_center()
      .children(
        shown.map((agent, idx) =>
          this.renderAgentStatus(
            t,
            agent.status,
            `plan-agent-spin-${planId}-${idx}`,
            true,
          ),
        ),
      )
      .when(extra > 0, (el) =>
        el.child(div().text_size(10).text_color(t.dim).child(`+${extra}`)),
      );
  }

  renderClosedPlanRow(t, active, wsKey, model, selected, wide) {
    const plan = model.plan;
    const isCompleted = plan.status === "completed";
    return stopMouseDown(
      h_flex()
        .id(`plan-row-${plan.id}`)
        .flex_none()
        .h(30)
        .px(10)
        .gap(7)
        .rounded(7)
        .items_center()
        .cursor_pointer()
        .when(selected, (el) => el.bg(t.selected))
        .hover((s) => s.bg(t.hover))
        .on_click((_e, clickCx) => this.selectPlan(active, wsKey, model, wide, clickCx))
        .child(
          isCompleted
            ? svg(CIRCLE_CHECK_SVG).size(12).flex_none().text_color(t.done ?? t.dim)
            : div().size(7).mx(2).flex_none().rounded(4).bg(t.dim),
        )
        .child(div().flex_none().text_size(11).text_color(t.dim).child(`#${plan.id}`))
        .child(
          div()
            .flex_1()
            .min_w(0)
            .truncate()
            .text_size(12)
            .text_color(selected ? t.foreground : t.dim)
            .child(plan.title ?? "Untitled plan"),
        )
        .child(
          div()
            .flex_none()
            .text_size(10.5)
            .text_color(t.dim)
            .child(String(model.totalCount)),
        ),
    );
  }

  renderOpenPlanRow(t, active, wsKey, model, selected, wide) {
    const plan = model.plan;
    const pending = this.pendingPlans.has(plan.id);
    const ratio = model.hasLoadedTasks
      ? `${model.summary.done}/${model.totalCount}`
      : `–/${model.totalCount}`;
    const glyphs = this.renderPlanListGlyphs(t, plan.id, model.agents);

    return stopMouseDown(
      v_flex()
        .id(`plan-row-${plan.id}`)
        .flex_none()
        .px(10)
        .py(8)
        .gap(6)
        .rounded(8)
        .cursor_pointer()
        .bg(selected ? t.selected : t.raised)
        .border(1)
        .border_color(planRowBorderColor(t, model.attention, selected))
        .hover((s) => s.bg(selected ? t.selected : t.hover))
        .on_click((_e, clickCx) => this.selectPlan(active, wsKey, model, wide, clickCx))
        .child(
          h_flex()
            .gap(6)
            .items_center()
            .child(div().flex_none().text_size(11).text_color(t.dim).child(`#${plan.id}`))
            .child(
              div()
                .flex_1()
                .min_w(0)
                .truncate()
                .text_size(12.5)
                .when(selected, (d) => d.font_semibold())
                .text_color(t.foreground)
                .child(plan.title ?? "Untitled plan"),
            )
            .when(plan.status === "draft", (el) =>
              el.child(this.renderBadge(t, "draft", planStatusColor(t, "draft"))),
            )
            .when(Boolean(glyphs), (el) => el.child(glyphs)),
        )
        .child(
          h_flex()
            .gap(8)
            .items_center()
            .child(
              div()
                .flex_1()
                .min_w(0)
                .child(this.renderSegmentBar(t, model.segments, 4, pending)),
            )
            .child(
              div()
                .flex_none()
                .text_size(10.5)
                .text_color(t.dim)
                .child(ratio),
            ),
        ),
    );
  }

  renderAgentRow(t, agent, paneList, agentList, showSource) {
    const pic = programIcon(agent.program, 13, t.foreground);
    const guessed = agent.level === "guess";
    const displayName = guessed ? `${agent.name} ?` : agent.name;

    return stopMouseDown(
      h_flex()
        .id(`term-${agent.address}`)
        .h(26)
        .px(8)
        .gap(6)
        .rounded(7)
        .items_center()
        .cursor_pointer()
        .when(agent.focused, (el) => el.bg(t.selected))
        .hover((s) => s.bg(t.hover))
        .on_click(() => openTerminal(agent.address, { paneList, agentList }))
        .children(
          (agent.treeLines ?? []).map((line) =>
            div()
              .self_start()
              .mt(-4)
              .w(9)
              .h(17)
              .flex_none()
              .when(Boolean(line), (el) => el.border_l(1.5).border_color(t.input ?? t.border))
              .when(line === "└" || line === "├", (el) => el.border_b(1.5).rounded_bl(5)),
          ),
        )
        .when(Boolean(pic), (el) => el.child(pic))
        .child(
          div()
            .flex_1()
            .min_w(0)
            .truncate()
            .text_size(12.5)
            .text_color(agentNameColor(t, guessed, agent.focused))
            .child(displayName),
        )
        .when(Boolean(agent.taskId), (el) =>
          el.child(
            div()
              .flex_none()
              .px(5)
              .py(1)
              .rounded(4)
              .bg(t.surface)
              .text_size(10.5)
              .text_color(t.dim)
              .child(`#${agent.taskId}`),
          ),
        )
        .child(
          div()
            .flex_none()
            .max_w(86)
            .truncate()
            .text_size(10.5)
            .text_color(t.dim)
            .child(agent.role),
        )
        .when(showSource && Boolean(agent.source), (el) =>
          el.child(
            div()
              .flex_none()
              .max_w(100)
              .truncate()
              .text_size(10.5)
              .text_color(t.dim)
              .child(agent.source),
          ),
        )
        .child(
          this.renderAgentStatus(t, agent.status, `agent-spin-${agent.address}`, false),
        ),
    );
  }

  renderTaskRow(t, planId, task, paneList, agentList) {
    const hasLive = Boolean(task.liveAgent);
    const hasCriteria = Number.isFinite(task.criteria_total) && task.criteria_total > 0;
    const criteriaText = hasCriteria
      ? `${task.criteria_met ?? 0}/${task.criteria_total}`
      : "";
    const pic = hasLive ? programIcon(task.liveAgent.program, 11, t.muted) : null;

    const row = h_flex()
      .id(`task-${planId}-${task.id}`)
      .h(26)
      .px(6)
      .gap(7)
      .rounded(6)
      .items_center()
      .when(hasLive, (el) =>
        el
          .cursor_pointer()
          .hover((s) => s.bg(t.hover))
          .on_click(() => openTerminal(task.liveAgent.address, { paneList, agentList })),
      )
      .child(this.renderTaskGlyph(t, task, planId))
      .child(
        div()
          .flex_1()
          .min_w(0)
          .truncate()
          .text_size(12.5)
          .text_color(taskTitleColor(t, task))
          .child(task.title ?? ""),
      )
      .when(Boolean(criteriaText), (el) =>
        el.child(
          div()
            .flex_none()
            .text_size(10.5)
            .text_color(
              task.criteria_met === task.criteria_total ? (t.done ?? t.dim) : t.dim,
            )
            .child(criteriaText),
        ),
      )
      .when(hasLive, (el) =>
        el.child(
          h_flex()
            .flex_none()
            .max_w(128)
            .px(5)
            .py(1.5)
            .gap(4)
            .rounded(4)
            .bg(t.surface)
            .items_center()
            .when(Boolean(pic), (chip) => chip.child(pic))
            .child(
              div()
                .min_w(0)
                .truncate()
                .text_size(10.5)
                .text_color(task.liveAgent.dim ? t.dim : t.muted)
                .child(task.liveAgent.name),
            ),
        ),
      )
      .when(!hasLive && Boolean(task.nonUuidClaim), (el) =>
        el.child(
          div()
            .flex_none()
            .max_w(108)
            .truncate()
            .text_size(10.5)
            .text_color(t.dim)
            .child(task.nonUuidClaim),
        ),
      )
      .when(task.queued, (el) =>
        el.child(
          div()
            .flex_none()
            .text_size(10.5)
            .text_color(t.dim)
            .child("queued"),
        ),
      );

    return hasLive ? stopMouseDown(row) : row;
  }

  renderSectionHeading(t, label, countText = "") {
    return h_flex()
      .px(4)
      .justify_between()
      .items_center()
      .child(div().text_size(11).font_semibold().text_color(t.dim).child(label))
      .when(Boolean(countText), (el) =>
        el.child(div().text_size(11).text_color(t.dim).child(countText)),
      );
  }

  renderPlanDetail(t, model, paneList, agentList, wide) {
    const plan = model.plan;
    const s = model.summary;
    const pending = this.pendingPlans.has(plan.id);
    const planColor = planStatusColor(t, plan.status);
    const nextKey = `next:${plan.id}`;
    const doneKey = `done:${plan.id}`;
    const doneCollapsedKey = `done-closed:${plan.id}`;
    const nextExpanded = this.expanded.has(nextKey);
    const defaultDoneOpen = !model.isOpenStatus
      || (model.nowTasks.length === 0 && model.nextTasks.length === 0);
    const doneExpanded = defaultDoneOpen
      ? !this.expanded.has(doneCollapsedKey)
      : this.expanded.has(doneKey);
    const shownNext = nextExpanded
      ? model.nextTasks
      : model.nextTasks.slice(0, NEXT_PREVIEW_COUNT);
    const hiddenNext = model.nextTasks.length - shownNext.length;
    const queuedCount = model.nextTasks.filter((task) => task.queued).length;
    const nextSubtitle = queuedCount > 0
      ? `${model.nextTasks.length} · ${queuedCount} queued`
      : String(model.nextTasks.length);

    return v_flex()
      .p(wide ? 14 : 10)
      .gap(12)
      .when(!wide, (el) =>
        el.rounded(8).bg(t.raised).border(1).border_color(t.border),
      )
      .child(
        v_flex()
          .gap(7)
          .child(
            h_flex()
              .gap(6)
              .items_center()
              .child(this.renderBadge(t, String(plan.status ?? "draft"), planColor))
              .when(Boolean(model.shortRef), (el) =>
                el.child(div().text_size(11).text_color(t.dim).truncate().child(model.shortRef)),
              )
              .child(div().flex_none().text_size(11).text_color(t.dim).child(`#${plan.id}`)),
          )
          .child(
            div()
              .w_full()
              .whitespace_normal()
              .font_semibold()
              .text_size(13.5)
              .text_color(t.foreground)
              .child(plan.title ?? "Untitled plan"),
          )
          .child(this.renderSegmentBar(t, model.segments, 5, pending))
          .child(
            h_flex()
              .gap(10)
              .items_center()
              .child(
                div()
                  .text_size(11)
                  .text_color(t.muted)
                  .child(`${s.done}/${model.totalCount} tasks`),
              )
              .when(s.doing > 0, (el) =>
                el.child(
                  div()
                    .text_size(11)
                    .text_color(t.working ?? t.accent)
                    .child(`${s.doing} active`),
                ),
              )
              .when(s.waiting > 0, (el) =>
                el.child(
                  div()
                    .text_size(11)
                    .text_color(t.blocked ?? t.accent)
                    .child(`${s.waiting} waiting`),
                ),
              )
              .when(s.criteriaTotal > 0, (el) =>
                el.child(
                  div()
                    .text_size(11)
                    .text_color(
                      s.unmetCriteria > 0 ? t.muted : (t.done ?? t.muted),
                    )
                    .child(`Criteria ${s.criteriaMet}/${s.criteriaTotal}`),
                ),
              ),
          ),
      )
      .when(!model.hasLoadedTasks && pending, (el) =>
        el.child(
          h_flex()
            .gap(8)
            .items_center()
            .child(this.renderSpinner(t, `detail-spin-${plan.id}`, 13, t.working ?? t.accent))
            .child(div().text_size(12).text_color(t.dim).child("Loading tasks…")),
        ),
      )
      .child(
        v_flex()
          .gap(3)
          .child(this.renderSectionHeading(t, "Agents", String(model.agents.length)))
          .when(model.agents.length === 0, (el) =>
            el.child(
              div()
                .px(6)
                .py(2)
                .text_size(11.5)
                .text_color(t.dim)
                .child("No live agents linked to this plan."),
            ),
          )
          .children(
            model.agents.map((agent) =>
              this.renderAgentRow(t, agent, paneList, agentList, wide),
            ),
          ),
      )
      .when(model.nowTasks.length > 0, (el) =>
        el.child(
          v_flex()
            .gap(2)
            .child(this.renderSectionHeading(t, "Now", String(model.nowTasks.length)))
            .children(
              model.nowTasks.map((task) =>
                this.renderTaskRow(t, plan.id, task, paneList, agentList),
              ),
            ),
        ),
      )
      .when(model.nextTasks.length > 0, (el) =>
        el.child(
          v_flex()
            .gap(2)
            .child(this.renderSectionHeading(t, "Next", nextSubtitle))
            .children(
              shownNext.map((task) =>
                this.renderTaskRow(t, plan.id, task, paneList, agentList),
              ),
            )
            .when(model.nextTasks.length > NEXT_PREVIEW_COUNT, (box) =>
              box.child(
                stopMouseDown(
                  div()
                    .id(`next-more-${plan.id}`)
                    .px(8)
                    .py(3)
                    .rounded(5)
                    .cursor_pointer()
                    .text_size(11)
                    .text_color(t.muted)
                    .hover((s2) => s2.bg(t.hover).text_color(t.foreground))
                    .on_click((_e, clickCx) => this.toggleExpanded(nextKey, clickCx))
                    .child(nextExpanded ? "Show fewer" : `+ ${hiddenNext} more`),
                ),
              ),
            ),
        ),
      )
      .when(model.doneTasks.length > 0, (el) =>
        el.child(
          v_flex()
            .gap(2)
            .child(
              stopMouseDown(
                h_flex()
                  .id(`done-toggle-${plan.id}`)
                  .px(4)
                  .py(3)
                  .gap(5)
                  .rounded(5)
                  .items_center()
                  .cursor_pointer()
                  .hover((s2) => s2.bg(t.hover))
                  .on_click((_e, clickCx) =>
                    this.toggleExpanded(defaultDoneOpen ? doneCollapsedKey : doneKey, clickCx),
                  )
                  .child(
                    svg(doneExpanded ? CHEVRON_DOWN_SVG : CHEVRON_RIGHT_SVG)
                      .size(12)
                      .flex_none()
                      .text_color(t.dim),
                  )
                  .child(
                    div()
                      .text_size(11)
                      .font_semibold()
                      .text_color(t.dim)
                      .child(`Done · ${model.doneTasks.length}`),
                  ),
              ),
            )
            .when(doneExpanded, (box) =>
              box.children(
                model.doneTasks.map((task) =>
                  this.renderTaskRow(t, plan.id, task, paneList, agentList),
                ),
              ),
            ),
        ),
      );
  }

  renderWorkspaceStrip(t, stripAgents, paneList, agentList) {
    if (stripAgents.length === 0) return null;
    const shown = this.stripExpanded
      ? stripAgents
      : stripAgents.slice(0, STRIP_PREVIEW_COUNT);
    const hiddenCount = stripAgents.length - shown.length;

    return v_flex()
      .flex_none()
      .p(8)
      .gap(2)
      .bg(t.chrome)
      .border_t(1)
      .border_color(t.border)
      .child(this.renderSectionHeading(t, "Workspace", String(stripAgents.length)))
      .children(
        shown.map((member) =>
          this.renderAgentRow(
            t,
            { ...member, treeLines: [], level: "sure", source: "", taskId: null },
            paneList,
            agentList,
            false,
          ),
        ),
      )
      .when(stripAgents.length > STRIP_PREVIEW_COUNT, (el) =>
        el.child(
          stopMouseDown(
            div()
              .id("strip-more")
              .px(8)
              .py(2.5)
              .rounded(5)
              .cursor_pointer()
              .text_size(11)
              .text_color(t.muted)
              .hover((s) => s.bg(t.hover).text_color(t.foreground))
              .on_click((_e, clickCx) => {
                this.stripExpanded = !this.stripExpanded;
                clickCx.notify();
              })
              .child(this.stripExpanded ? "Show fewer" : `+ ${hiddenCount} more`),
          ),
        ),
      );
  }

  renderEmptyWorkspace(t) {
    return v_flex()
      .flex_1()
      .p(14)
      .child(
        div()
          .p(12)
          .rounded(8)
          .bg(t.raised)
          .text_color(t.muted)
          .whitespace_normal()
          .child(
            "No active Factory terminals found. Start Foreman with runtime = 'herdr' "
            + "(factory.workspace label) to inspect plans and fleet terminals.",
          ),
      );
  }

  renderPlanListItems(t, active, wsKey, boardModel, paneList, agentList, wide) {
    const items = [];
    for (const model of boardModel.plans) {
      const selected = boardModel.openPlanId === model.plan.id;
      const row = model.isOpenStatus
        ? this.renderOpenPlanRow(t, active, wsKey, model, selected, wide)
        : this.renderClosedPlanRow(t, active, wsKey, model, selected, wide);
      items.push(row);
      if (!wide && selected) {
        items.push(this.renderPlanDetail(t, model, paneList, agentList, false));
      }
    }
    return items;
  }

  renderLoadedBoard(t, active, wsKey, boardModel, paneList, agentList, wide) {
    const strip = this.renderWorkspaceStrip(t, boardModel.stripAgents, paneList, agentList);
    const listScroll = v_flex()
      .id("list-scroll")
      .flex_1()
      .min_h(0)
      .p(10)
      .gap(6)
      .overflow_y_scrollbar()
      .child(this.renderSectionHeading(t, "Plans", String(boardModel.plans.length)))
      .when(boardModel.plans.length === 0, (el) =>
        el.child(
          div()
            .p(8)
            .text_size(12)
            .text_color(t.dim)
            .child("No matching plans."),
        ),
      )
      .children(
        this.renderPlanListItems(t, active, wsKey, boardModel, paneList, agentList, wide),
      );

    if (!wide) {
      return stopMouseDown(
        v_flex()
          .id("body")
          .flex_1()
          .min_h(0)
          .child(listScroll)
          .when(Boolean(strip), (el) => el.child(strip)),
      );
    }

    const listW = clamp(248, Math.round(this.logicalWidth() * 0.36), 306);
    const selected = boardModel.selectedPlan;
    const detailId = selected ? `detail-scroll-${selected.plan.id}` : "detail-scroll-empty";

    return stopMouseDown(
      h_flex()
        .id("body")
        .flex_1()
        .min_h(0)
        .items_stretch()
        .child(
          v_flex()
            .w(listW)
            .h_full()
            .flex_none()
            .min_h(0)
            .border_r(1)
            .border_color(t.border)
            .child(listScroll)
            .when(Boolean(strip), (el) => el.child(strip)),
        )
        .child(
          v_flex()
            .id(detailId)
            .h_full()
            .flex_1()
            .min_w(0)
            .min_h(0)
            .overflow_y_scrollbar()
            .when(!selected, (el) =>
              el.child(
                div()
                  .p(16)
                  .text_size(12.5)
                  .text_color(t.dim)
                  .child("Select a plan to view linked agents and tasks."),
              ),
            )
            .when(Boolean(selected), (el) =>
              el.child(this.renderPlanDetail(t, selected, paneList, agentList, true)),
            ),
        ),
    );
  }

  renderWorkspaceBody(t, active, wsKey, boardModel, paneList, agentList, wide) {
    if (!active) return stopMouseDown(this.renderEmptyWorkspace(t));
    if (!this.board && this.loading) {
      return stopMouseDown(
        v_flex()
          .id("body")
          .flex_1()
          .min_h(0)
          .justify_between()
          .child(this.renderLoadingSkeleton(t))
          .when(active.fleet.length > 0, (el) =>
            el.child(this.renderWorkspaceStrip(t, active.fleet, paneList, agentList)),
          ),
      );
    }
    if (!this.board && this.error) {
      return stopMouseDown(
        v_flex()
          .id("body")
          .flex_1()
          .min_h(0)
          .justify_between()
          .child(
            v_flex()
              .p(14)
              .gap(8)
              .child(
                div()
                  .p(12)
                  .rounded(8)
                  .border(1)
                  .border_color(t.blocked ?? t.border)
                  .whitespace_normal()
                  .text_size(12)
                  .text_color(t.blocked ?? t.foreground)
                  .child(this.error),
              ),
          )
          .when(active.fleet.length > 0, (el) =>
            el.child(this.renderWorkspaceStrip(t, active.fleet, paneList, agentList)),
          ),
      );
    }
    if (!boardModel) {
      const emptyModel = buildBoard({ fleet: active.fleet, wide });
      return this.renderLoadedBoard(t, active, wsKey, emptyModel, paneList, agentList, wide);
    }
    return this.renderLoadedBoard(t, active, wsKey, boardModel, paneList, agentList, wide);
  }

  render(cx) {
    if (this.wasHidden && appWindow()?.visible !== false && !checking()) {
      this.wasHidden = false;
      this.refresh(cx, { manual: false });
    }
    const t = theme();
    const paneList = panes();
    const agentList = agents();
    const workspaces = discoverWorkspaces(
      terminals(), spaces(), props()?.trustedWorkspaces,
    );
    const active = this.activeWorkspace(workspaces);
    const wsKey = active ? workspaceKey(active) : "";
    const wide = this.isWide();
    const overlayId = props()?.overlay;
    const boardModel = active && this.board?.key === wsKey
      ? buildBoard({
          plans: this.board.plans,
          tasksByPlan: this.board.tasksByPlan,
          fleet: active.fleet,
          sessions: this.sessionsForWorkspace(wsKey),
          machine: active.machine,
          showAll: this.showAllPlans,
          requestedOpenPlanId: this.openPlanByWs[wsKey],
          wide,
        })
      : null;

    return v_flex()
      .id("forgetful-factory-root")
      .size_full()
      .min_h(0)
      .bg(t.surface)
      .text_size(13)
      .text_color(t.foreground)
      .on_size_change((size, sizeCx) => {
        if (size?.width && size.width !== this.width) {
          this.width = size.width;
          sizeCx.notify();
        }
      })
      .child(this.renderHeader(t, active, boardModel, overlayId, wide))
      .when(workspaces.length > 1, (el) =>
        el.child(this.renderWorkspaceTabs(t, workspaces, active)),
      )
      .when(Boolean(this.error && this.board), (el) =>
        el.child(this.renderErrorStrip(t)),
      )
      .child(this.renderWorkspaceBody(t, active, wsKey, boardModel, paneList, agentList, wide));
  }
}
