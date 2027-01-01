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
const members = app.vault.getMarkdownFiles().filter(f => f.path.startsWith("40-order/inquisitors/") && f.name.endsWith(".charter.md")).map(f => f.basename.replace(/\.charter$/, "")).sort();
if (!members.length) stop("create the inquisitor's charter first");
const name = await pick("Inquisitor", members);
await place(`40-order/inquisitors/${name}.rubric`);
tR += `---
type: rubric
name: ${name}
rubric_version: 1.0
updated: ${today}
---

## Scoring scale

## Criteria
1.
`;
%>
