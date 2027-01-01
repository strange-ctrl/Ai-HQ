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
const slug = await ask("New project slug (kebab-case, permanent)");
if (slug === "ttrpg-campaigns") stop("ttrpg-campaigns is a grouping folder, not a slug");
if (slugs.includes(slug)) stop(slug + " already exists");
const clash = slugs.find(e => slug.startsWith(e + "-") || e.startsWith(slug + "-"));
if (clash) stop("prefix rule: " + slug + " clashes with " + clash);
const group = await pick("Where does it live?", ["top level (20-projects/)", "campaign (20-projects/ttrpg-campaigns/)"]);
const kind = await pick("Kind", ["build", "knowledge", "conversation", "toolkit"]);
const dir = group.startsWith("campaign") ? "20-projects/ttrpg-campaigns/" + slug : "20-projects/" + slug;
await place(`${dir}/${slug}.project`);
tR += `---
type: project
slug: ${slug}
kind: ${kind}
repo:
work_vault:
links: []
load: []
inquisitors: []
wardens: []
---

# ${slug}

## What

## Why

## Paths and links
`;
%>
