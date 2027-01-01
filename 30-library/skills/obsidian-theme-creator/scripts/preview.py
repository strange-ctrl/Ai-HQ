#!/usr/bin/env python3
"""Show one or more Obsidian themes on the same sample window, in one page.

    python3 preview.py A/theme.css B/theme.css [--names "Name A,Name B"]
        [--folders "Inbox,Projects"] [--vault "My vault"] -o mockups.html

The page needs nothing from the internet. It has a light and dark switch,
and measures the contrast of all the text it shows. Add ?mode=light to its
address to open in light.
"""
import argparse, html, json, re
from pathlib import Path

WINDOW = Path(__file__).resolve().parent.parent / "assets" / "window.html"

PAGE = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Theme preview</title><style>
body{font:15px/1.5 -apple-system,BlinkMacSystemFont,sans-serif;margin:0;padding:24px;background:#e9e9ea;color:#1d1d1f}
header{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-bottom:20px}header p{margin:0;flex:1;min-width:16rem}
button{font:inherit;padding:8px 16px;border:1px solid #6e6e73;background:#fff;color:#1d1d1f;border-radius:6px;cursor:pointer}
button:focus-visible{outline:3px solid #0058b0;outline-offset:2px}
section{margin:0 auto 32px;max-width:1120px}h2{font-size:18px;margin:0 0 8px}
iframe{width:100%;height:860px;border:0;border-radius:10px;box-shadow:0 2px 14px #0003;display:block}
.r{margin:8px 0 0}.r ul{margin:4px 0}
</style></head><body><header><p>A close picture of Obsidian, not the app itself. Each window scrolls.</p><button id="m"></button></header>
<main></main><script>
const T=__DATA__;let mode=new URLSearchParams(location.search).get('mode')==='light'?'light':'dark';
const main=document.querySelector('main'),btn=document.getElementById('m');
function parse(c){let m=c.match(/^color\(srgb ([^)]+)\)/);if(m){let n=m[1].split(/[\s\/]+/).map(Number);return[n[0]*255,n[1]*255,n[2]*255,n[3]??1]}
 m=c.match(/^rgba?\(([^)]+)\)/);if(m){let n=m[1].split(/[\s,\/]+/).map(Number);return[n[0],n[1],n[2],n[3]??1]}return null}
const over=(a,b)=>[0,1,2].map(i=>a[i]*a[3]+b[i]*(1-a[3])).concat(1);
const lum=c=>[.2126,.7152,.0722].reduce((s,w,i)=>{let x=c[i]/255;return s+w*(x<=.04045?x/12.92:((x+.055)/1.055)**2.4)},0);
const ratio=(a,b)=>{let x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
function measure(doc){const win=doc.defaultView,bad=[],unread=[];let n=0;
 const w=doc.createTreeWalker(doc.body,4);
 while(w.nextNode()){const t=w.currentNode.textContent.trim();if(!t)continue;let e=w.currentNode.parentElement,chain=[],op=1;
  if(/STYLE|SCRIPT/.test(e.tagName))continue;
  const st=win.getComputedStyle(e);for(let p=e;p;p=p.parentElement){const s=win.getComputedStyle(p);chain.push(s);op*=+s.opacity}
  let bg=[255,255,255,1],ok=true;
  for(const s of chain.reverse()){const c=parse(s.backgroundColor);if(!c||s.backgroundImage!=='none'){ok=false;break}bg=over(c,bg)}
  const f=parse(st.color);n++;if(!ok||!f){unread.push(t.slice(0,40));continue}
  f[3]*=op;const r=ratio(over(f,bg),bg);if(r<4.5)bad.push(t.slice(0,40)+' ('+r.toFixed(2)+' to 1)')}
 return{n,bad,unread}}
function show(f,out){const d=f.contentDocument;d.body.className='theme-'+mode+' mod-macos';
 setTimeout(()=>{const m=measure(d);out.textContent='';out.dataset.result=mode+': '+(m.n-m.bad.length-m.unread.length)+' of '+m.n+' pass';
  out.append(out.dataset.result.replace(/^\w+: /,'Readability in '+mode+' mode: ')+' (4.5 to 1)');
  const list=m.bad.concat(m.unread.map(x=>x+' (couldn\u2019t be measured)'));if(list.length){const u=document.createElement('ul');for(const x of list){const l=document.createElement('li');l.textContent=x;u.append(l)}out.append(u)}},400)}
const all=T.map(t=>{const s=document.createElement('section'),h=document.createElement('h2'),f=document.createElement('iframe'),o=document.createElement('div');
 h.textContent=t.name;f.title=t.name;o.className='r';f.onload=()=>show(f,o);f.srcdoc=t.html;s.append(h,f,o);main.append(s);return[f,o]});
function label(){btn.textContent='Show '+(mode==='dark'?'light':'dark')+' mode'}label();
btn.onclick=()=>{mode=mode==='dark'?'light':'dark';label();all.forEach(a=>show(...a))};
</script></body></html>"""


def folder_html(names):
    out = []
    for i, n in enumerate(names):
        e = html.escape(n, quote=True)
        kids = "" if i else ('<div class="tree-item-children nav-folder-children">'
            f'<div class="tree-item nav-file"><div class="tree-item-self nav-file-title is-active" data-path="{e}/Sample note.md">Sample note</div></div>'
            f'<div class="tree-item nav-file"><div class="tree-item-self nav-file-title" data-path="{e}/Another note.md">Another note</div></div></div>')
        out.append(f'<div class="tree-item nav-folder{"" if i else " open"}"><div class="tree-item-self nav-folder-title" data-path="{e}">'
                   f'<div class="tree-item-icon collapse-icon"></div><div class="tree-item-inner">{e}</div></div>{kids}</div>')
    return "".join(out)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("css", nargs="+"); a.add_argument("-o", "--out", required=True)
    a.add_argument("--names", default=""); a.add_argument("--folders", default="Inbox,Projects,Library,Archive"); a.add_argument("--vault", default="Vault")
    a = a.parse_args()
    names = [x.strip() for x in a.names.split(",")] if a.names else [Path(c).resolve().parent.name for c in a.css]
    if len(names) != len(a.css): raise SystemExit(f"{len(a.css)} themes but {len(names)} names")
    window = WINDOW.read_text(encoding="utf-8")
    window = window.replace("/*FOLDERS*/", folder_html([f.strip() for f in a.folders.split(",") if f.strip()])).replace("/*VAULT*/", html.escape(a.vault))
    data = []
    for c, n in zip(a.css, names):
        css = re.sub(r"</(style)", r"<\\/\1", Path(c).read_text(encoding="utf-8"), flags=re.I)
        data.append({"name": n, "html": window.replace("/*THEME*/", css)})
    Path(a.out).write_text(PAGE.replace("__DATA__", json.dumps(data).replace("</", "<\\/")), encoding="utf-8")
    print(f"Saved {a.out}: {len(data)} window{'s' if len(data) != 1 else ''}")


if __name__ == "__main__": main()
