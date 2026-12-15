// Checks every K-13 case against the tier table and the action precedence in prompt P1.
const fs = require("fs"), path = require("path");
const { decideTier } = require("../js/tiers.js");
const table = JSON.parse(fs.readFileSync(path.join(__dirname, "../data/tier_table.json"), "utf8"));
const { cases } = JSON.parse(fs.readFileSync(path.join(__dirname, "../data/k13_cases.json"), "utf8"));
const order = table.decision.order;
let fails = 0;
const fail = (id, msg) => { fails++; console.log(`FAIL ${id}: ${msg}`); };
for (const c of cases) {
  const fileTier = decideTier(table, c.file.answers).tier;
  if (fileTier !== c.file.tier) fail(c.id, `file tier ${c.file.tier} but table gives ${fileTier}`);
  const ev = c.evidence, merged = { ...c.file.answers, ...ev.answers };
  const missing = !ev.responded || (ev.missing || []).length > 0 || Object.values(merged).some(v => v === null);
  const conflict = (ev.conflicts || []).length > 0;
  let newTier = null;
  if (!missing) newTier = decideTier(table, merged).tier;
  // Precedence in P1: conflict > missing > tier change > updates > no change
  const derived = conflict ? "hand_over_cannot_assess" : missing ? "send_back_for_more"
    : newTier !== c.file.tier ? "flag_tier_change_for_analyst"
    : (ev.changes || []).length ? "confirm_with_updates" : "confirm_no_change";
  if (derived !== c.expected_action) fail(c.id, `expected ${c.expected_action}, precedence gives ${derived}`);
  if (!missing && c.expected_tier && newTier !== c.expected_tier) fail(c.id, `expected tier ${c.expected_tier}, table gives ${newTier}`);
  for (const [q, v] of Object.entries(merged)) {
    if (v === null) continue;
    const qd = table.questions.find(x => x.id === q);
    if (!qd || !qd.options.some(o => o.value === v)) fail(c.id, `answer ${q}=${v} not in the tier table`);
  }
}
console.log(fails ? `${fails} problem(s) in ${cases.length} cases` : `all ${cases.length} K-13 cases agree with the tier table and P1 precedence`);
process.exit(fails ? 1 : 0);
