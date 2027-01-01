<%*
// Claude-HQ template. Run it with "Templater: Create <name>". It asks for a slug and names the file itself.
// Cancelling any prompt stops the template, so no dated file is ever named without its slug.
// If you cancel, you're left with an empty "Untitled" note, which you can delete.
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
const members = app.vault.getMarkdownFiles().filter(f => f.path.startsWith("40-order/") && f.name.endsWith(".charter.md")).map(f => f.basename.replace(/\.charter$/, "")).sort();
const auditor = members.length ? await pick("Auditor", members) : await ask("Auditor name (no charters exist yet)");
const target = await pick("Target project (or all)", [...slugs, "all"]);
const audit = await pick("Audit type", ["diff", "full"]);
const dir = target === "all" ? "40-order/reports" : dirOf(target) + "/reports";
await place(`${dir}/${today}-${auditor}-${target}`);
tR += `---
type: report
cssclasses:
  - hq-report
auditor: ${auditor}
target: ${target}
rubric_version:
audit: ${audit}
phase:
score:
max_score: 100
date: ${today}
open_findings: 0
---

## Summary

## Scores by criterion

## Findings
- [ ] ID · severity · finding → fix · patch:
`;
%>
