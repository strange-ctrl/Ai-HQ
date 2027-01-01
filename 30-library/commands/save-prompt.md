---
type: command
command: save prompt as <name>
does: Tidies a prompt, shows you, then keeps it
order: 11
---
1. Write a general version, with `<detail>` where things change. Show Rick and wait for his yes.
2. Save it: `hq.py prompt-save "<name>" --project <project>` with the text on standard input. Useful everywhere: leave out `--project`.
