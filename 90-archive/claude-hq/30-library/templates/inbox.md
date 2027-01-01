<%*
// Claude-HQ template. Run it with "Templater: Create <name>". It asks for a slug and names the file itself.
// Cancelling any prompt stops the template, so no dated file is ever named without its slug.
// If you cancel, you're left with an empty "Untitled" note, which you can delete.
// Inbox limits: body ≤120 words (links and frontmatter excluded) · Ask 1–2 lines · Context = links (or one line ≤15 words)
// ≤5 questions, Q1… one line each · options ≤8 words, tick one, mark **(recommended)** · Why: one line ≤15 words, only if needed
// You tick the `done` checkbox property when finished; approvals tick Approve / Changes / Reject under ## Decision.
// No evidence, tables, examples or restated answers: put detail under a final "## Detail" heading. Claude reads only above it.
// from: me = written by Rick, hidden from "Needs you". Claude always writes from: claude, or Rick never sees the item (B001).
// One round per file: on processing, Claude sets status: closed and adds one "Outcome: …" line; follow-ups get a new item.
const kebab = s => (s || "").trim().toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
const stop = m => { new Notice("Template cancelled: " + m, 8000); throw new Error(m); };
const projects = app.vault.getMarkdownFiles().filter(f => f.path.startsWith("20-projects/") && f.name.endsWith(".project.md"));
const slugs = projects.map(f => f.basename.replace(/\.project$/, "")).sort();
const dirOf = s => projects.find(f => f.basename === s + ".project").parent.path;
const pick = async (q, opts) => { const v = await tp.system.suggester(opts, opts, false, q); if (!v) stop(q + " is required"); return v; };
const pickSlug = async () => { if (!slugs.length) stop("no projects exist yet"); return await pick("Which project? (slug)", slugs); };
const ask = async (q, d) => { const v = kebab(await tp.system.prompt(q, d || "")); if (!v) stop(q + " is required"); return v; };
const place = async p => { const b = p.split("/").pop(); if (app.vault.getMarkdownFiles().some(f => f.basename === b)) stop("a file named " + b + " already exists"); await tp.file.move(p); };
const today = tp.date.now("YYYY-MM-DD");
const slug = await pickSlug();
const kind = await pick("Kind", ["request", "question", "approval", "review", "fyi"]);
const from = await pick("Who is it from? (me = Rick, claude = Claude)", ["me", "claude"]);
const priority = await pick("Priority", ["high", "med", "low"]);
const title = await ask("Short title (a few words)");
await place(`10-inbox/${today}-${slug}-${title}`);
const q = `## Q1. \n- [ ] a.  **(recommended)**\n- [ ] b. \n> Answer:\n`;
const body = {
  request:  `## Ask\n\n`,
  question: `## Ask\n\n\n## Context\n\n\n${q}`,
  approval: `## Ask\n\n\n## Context\n\n\n## Decision\n- [ ] Approve\n- [ ] Changes (write them below)\n- [ ] Reject\n> Changes:\n`,
  review:   `## Ask\nReview the findings.\n\n## Context\n\n\n## F1. \n- [ ] accept\n- [ ] dismiss\n- [ ] later\n`,
  fyi:      `## Ask\nNo answer needed. Tick done at the top once read.\n\n## Context\n\n`,
}[kind];
tR += `---
type: inbox
cssclasses:
  - hq-inbox
kind: ${kind}
project: ${slug}
from: ${from}
status: open
done: false
${kind === "approval" ? "decision: pending\n" : ""}priority: ${priority}
created: ${today}
closed:
---
${body}`;
%>
