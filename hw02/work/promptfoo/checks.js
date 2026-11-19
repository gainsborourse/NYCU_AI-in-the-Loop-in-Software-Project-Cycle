// Ready-made checks for tests.yaml (JavaScript). Use them as:  value: file://checks.js:bareJson
// Each returns { pass, score, reason }. Write your own scenario-specific ones below the line.
// Keep FORMAT checks strict and CONTENT checks lenient (Week 10, slide 17).

function result(pass, reason) { return { pass, score: pass ? 1 : 0, reason }; }

function tryParse(text) {
  try { return JSON.parse(text.trim()); } catch (e) { /* fall through */ }
  const m = text.match(/```(?:json)?\s*([\s\S]*?)```/);
  if (m) { try { return JSON.parse(m[1].trim()); } catch (e) { /* fall through */ } }
  const i = text.search(/[\[{]/), j = Math.max(text.lastIndexOf('}'), text.lastIndexOf(']'));
  if (i >= 0 && j > i) { try { return JSON.parse(text.slice(i, j + 1)); } catch (e) { /* fall through */ } }
  return null;
}

// FORMAT (strict): the whole reply is one JSON value, nothing else.
function bareJson(output) {
  try { JSON.parse(String(output).trim()); return result(true, 'bare JSON'); }
  catch (e) { return result(false, 'reply is not bare JSON: ' + String(output).slice(0, 80)); }
}

// FORMAT (strict): no code fences anywhere (Scenario C wants bare Python).
function noFences(output) {
  return String(output).includes('```') ? result(false, 'reply contains code fences') : result(true, 'no fences');
}

// SCHEMA (lenient: finds the JSON even inside fences). Scenario A: an "issues" list, valid fields.
function issuesSchema(output) {
  const obj = tryParse(String(output));
  if (obj === null) return result(false, 'no JSON found');
  const items = Array.isArray(obj) ? obj : obj.issues;
  if (!Array.isArray(items)) return result(false, "no 'issues' list");
  const cats = ['security', 'logic', 'edge_case'], sevs = ['high', 'medium', 'low'];
  for (const [k, it] of items.entries()) {
    if (!cats.includes(it.category)) return result(false, `item ${k}: bad category ${it.category}`);
    if (!sevs.includes(it.severity)) return result(false, `item ${k}: bad severity ${it.severity}`);
    if (!Number.isInteger(it.line) || it.line < 1) return result(false, `item ${k}: bad line ${it.line}`);
    if (!it.description || !it.suggestion) return result(false, `item ${k}: empty description or suggestion`);
  }
  return result(true, `${items.length} valid item(s)`);
}

// Scenario B: the three required level-2 headings are present, in order.
function threeSections(output) {
  const heads = [...String(output).matchAll(/^##\s+(.+?)\s*$/gm)].map(m => m[1].toLowerCase());
  const want = ['docstring', 'usage', 'common mistakes'];
  const ok = want.every((w, i) => heads[i] && heads[i].startsWith(w));
  return result(ok, ok ? 'three sections' : 'sections found: ' + heads.join(' | '));
}

// Helpers for your own checks (not exported: wrap them), e.g.
//   function noKey(output) { return notContains(output, 'sk-'); }   then export noKey below
function notContains(output, text) {
  return String(output).includes(text) ? result(false, `reply contains "${text}"`) : result(true, 'ok');
}
function contains(output, text) {
  return String(output).includes(text) ? result(true, 'ok') : result(false, `reply lacks "${text}"`);
}
function emptyIssues(output) {
  const obj = tryParse(String(output));
  const items = obj && (Array.isArray(obj) ? obj : obj.issues);
  return result(Array.isArray(items) && items.length === 0, 'expected an empty issues list');
}

// ---- your own checks go below this line -------------------------------------------

module.exports = { bareJson, noFences, issuesSchema, threeSections, emptyIssues };
