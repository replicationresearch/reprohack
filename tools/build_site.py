# -*- coding: utf-8 -*-
"""Build the ReproHack website (index.html) in the style of replicationresearch.org article pages.
Output: site/index.html, site/overview_table.json, site/reports/ and site/codex-reports/."""
import json, os, re, sys, io, html, shutil
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(ROOT, "site")
DATA = os.path.join(ROOT, "overview_table.json")
REPORTS = os.path.join(ROOT, "reports")
ARCHIVE = os.path.join("reports", "previous-versions")
CODEX_REPORTS = "codex-reports"
os.makedirs(os.path.join(OUTDIR, "reports"), exist_ok=True)
for directory in (ARCHIVE, CODEX_REPORTS):
    if os.path.isdir(os.path.join(ROOT, directory)):
        shutil.copytree(os.path.join(ROOT, directory), os.path.join(OUTDIR, directory), dirs_exist_ok=True)

with open(DATA, encoding='utf-8') as f:
    data = json.load(f)
with open(os.path.join(ROOT, "tools", "codex_comparisons.json"), encoding='utf-8') as f:
    comparisons = json.load(f)
data["rows"] = [r for r in data["rows"] if not r.get("hidden")]  # hidden = unlisted pending author permission
rows = data["rows"]

def esc(s): return html.escape(str(s))
def anchor_for(n): return re.sub(r'[^A-Za-z0-9]+', '_', n).strip('_')

def count_severity(content):
    c = {"P0": 0, "P1": 0, "P2": 0, "P3": 0}
    for s in c:
        m = re.search(r'\|\s*' + s + r'\s+[^|]*\|\s*([0-9]+)\s*\|', content)
        if m: c[s] = int(m.group(1))
    return c

GROUP_COLORS = {"AI": "#f3e8fb", "Computational Modelling": "#e3f0fa", "Organizational Behavior": "#e6f5e8",
                "Psychology (cognitive)": "#fdf1e0", "Psychology (neuroscience)": "#fce7ee", "Social Sciences": "#e9edf5"}
SEVS = ["P0", "P1", "P2", "P3"]

md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'attr_list'])

def link_or_dash(v):
    v = (v or "").strip()
    if not v: return "&mdash;"
    if v.startswith("http"): return f'<a href="{esc(v)}">{esc(v)}</a>'
    return esc(v)

# ---- counts + reports ----
sections, grouped, tbody, totals = [], [], [], {s: 0 for s in SEVS}
prev = None
for r in rows:
    rp = r.get("repro_report")
    path = os.path.join(REPORTS, rp) if rp else None
    counts = None
    has_report = rp and path and os.path.exists(path)
    if has_report:
        content = open(path, encoding='utf-8', errors='replace').read()
        counts = r["severity_counts"] if "severity_counts" in r else count_severity(content)
        if counts is not None:
            for s in SEVS: totals[s] += counts[s]
        shutil.copyfile(path, os.path.join(OUTDIR, "reports", rp))
        a = anchor_for(rp)
        body = md.convert(content); md.reset()
        body = body.replace('href="previous-versions/', 'href="reports/previous-versions/')
        title = r.get("short_title") or r.get("target")
        comparison = ""
        if rp in comparisons:
            note = comparisons[rp]
            audit_label = note.get("audit_label", "DeepSeek")
            codex_report = note.get("report_url")
            report_link = ""
            if codex_report:
                if not os.path.isfile(os.path.join(OUTDIR, codex_report)):
                    raise FileNotFoundError(f"Missing Codex report for {rp}: {codex_report}")
                report_link = f" <a href='{esc(codex_report)}'>Read the Codex report</a>."
            comparison = (
                f"<div class='codex-comparison' role='note' aria-labelledby='{a}_codex'>\n"
                f"<h4 id='{a}_codex'>Codex cross-check</h4>\n"
                f"<p><strong>Errors and limitations in the {esc(audit_label)} audit</strong>{esc(note['audit_issue'])}</p>\n"
                f"<p><strong>What Codex did differently</strong>{esc(note['codex_method'])}{report_link}</p>\n"
                "</div>\n"
            )
        sections.append(
            f"<section class='report' id='{a}'>\n<p class='section-label'>{esc(r['group'])}</p>\n"
            f"<h3 class='report-title'>{esc(title)}</h3>\n"
            f"<p class='meta'><a href='reports/{esc(rp)}'>{esc(rp)}</a> &middot; Team: {esc(r['members'])}</p>\n"
            f"{comparison}<div class='report-body'>{body}</div>\n</section>")
        if not grouped or grouped[-1][0] != r['group']: grouped.append((r['group'], []))
        grouped[-1][1].append((a, title))
    t = (r.get('target') or '').strip()
    tlink = f'<a href="{esc(t)}">{esc(t)}</a>' if t.startswith("http") else (esc(t) or "&mdash;")
    info = ""
    if r.get('paper') and rp:
        info = f"<button type='button' class='paper-info' onclick=\"showPaper('{esc(rp)}')\">Abstract</button>"
    rcell = f"<a href='#{anchor_for(rp)}'>Report</a>" if has_report else "&mdash;"
    sev = "".join(f"<td class='num'>{counts[s] if counts else '&mdash;'}</td>" for s in SEVS)
    cls = " class='group-start'" if prev is not None and r['group'] != prev else ""
    prev = r['group']
    gstyle = f" style='background:{GROUP_COLORS.get(r['group'], '')}'"
    tbody.append(f"<tr{cls}><td{gstyle}>{esc(r['group'])}</td><td>{esc(r['members'])}</td>"
                 f"<td class='target'>{tlink}{info}</td><td>{link_or_dash(r['data'])}</td><td>{rcell}</td>{sev}"
                 f"<td class='summ'>{esc(r['summary'])}</td></tr>")
done = len(sections)
tbody.append(f"<tr class='total'><td colspan='5'>Total ({done} completed reports)</td>"
             + "".join(f"<td class='num'>{totals[s]}</td>" for s in SEVS) + "<td></td></tr>")
overview = ("<div class='table-wrap'><table class='overview'><thead><tr><th>Group</th><th>Members</th><th>Target</th><th>Data</th>"
            "<th>Report</th>" + "".join(f"<th>{s}</th>" for s in SEVS) + "<th>ReproAI summary</th></tr></thead><tbody>"
            + "\n".join(tbody) + "</tbody></table></div>")

toc = ['<li><a href="#overview">Overview of all checks</a></li>']
for g, items in grouped:
    toc.append(f'<li class="toc-group">{esc(g)}</li>')
    for a, t in items: toc.append(f'<li class="toc-item"><a href="#{a}">{esc(t)}</a></li>')
toc_html = "<ul>" + "\n".join(toc) + "</ul>"

papers = {r['repro_report']: {"title": r['paper'].get('title', ''), "authors": r['paper'].get('authors', []),
                              "abstract": r['paper'].get('abstract', ''), "doi": r['paper'].get('doi', '')}
          for r in rows if r.get('paper') and r.get('repro_report')}
with open(os.path.join(OUTDIR, "overview_table.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
if os.path.exists(os.path.join(ROOT, "REPROHACK_OVERVIEW.md")):
    shutil.copyfile(os.path.join(ROOT, "REPROHACK_OVERVIEW.md"), os.path.join(OUTDIR, "REPROHACK_OVERVIEW.md"))

ABSTRACT = ("ReproHack Münster 2026 asked research teams to check the computational reproducibility of nine papers "
            "across psychology, the social sciences, organisational behaviour and computational biology. "
            "The ReproAI workflow inventories claims, traces them to the available data and code, and assesses discrepancies "
            "on a four-level severity scale (P0&ndash;P3). Five reports were rerun against the versions of record "
            "and their published supplements in December 2026. Each links to its previous version.")
LAY = ("The checks ask whether the main numbers in each paper can be recovered from the available materials. "
       "Where computation was possible, many headline results reproduced. The reports explain numerical discrepancies "
       "and identify which results remain unverified.")

PAPERS_JSON = json.dumps(papers, ensure_ascii=False).replace("</", "<" + chr(92) + "/")
SEVBOX = "".join(f"<div><b>{totals[s]}</b><small>{s}</small></div>" for s in SEVS)
SECTIONS = "".join(sections)
doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ReproHack Münster: Reproducibility Checks</title>
<meta name="description" content="AI-assisted reproducibility checks of nine published papers, ReproHack Münster 2026.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23009dd0'/%3E%3Cpath d='M15 34 L27 46 L49 20' fill='none' stroke='%23fff' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root {{ --accent:#009dd0; --accent-dark:#00769c; --accent-soft:#e6f5fa; --accent-deep:#006080; --ink:#1c2733; --ink-soft:#4a5866;
  --muted:#75828f; --rule:#e3e8ed; --bg:#fff; --bg-alt:#f6f8fa; --dark:#262d34;
  --serif:"Source Serif 4",Charter,Cambria,Georgia,serif; --sans:"Source Sans 3",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;
  --shadow:0 1px 2px rgba(28,39,51,.06),0 4px 16px rgba(28,39,51,.07); --radius:10px; --body-font:var(--sans); --fs:1.03rem; }}
:root[data-theme=dark] {{ --ink:#e6ecf2; --ink-soft:#b6c2cf; --muted:#8c99a6; --rule:#3a444e; --bg:#1b2026; --bg-alt:#232a31; --accent-soft:#1f3640; --accent:#38b6e0; --accent-deep:#7fd0ec; }}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; scroll-padding-top:84px; }}
body {{ margin:0; font-family:var(--sans); font-size:1.03rem; line-height:1.65; color:var(--ink); background:var(--bg); }}
a {{ color:var(--accent-dark); }} :root[data-theme=dark] a {{ color:var(--accent); }}
h1,h2,h3,h4 {{ font-family:var(--serif); color:var(--ink); line-height:1.25; }}
.wrap {{ max-width:1120px; margin:0 auto; padding:0 24px; }}
header.site {{ position:sticky; top:0; z-index:50; background:rgba(38,45,52,.97); color:#fff; }}
header.site .wrap {{ display:flex; align-items:center; gap:1.5rem; min-height:64px; flex-wrap:wrap; }}
.brand {{ display:flex; align-items:center; gap:.6rem; color:#fff; text-decoration:none; font-weight:700; letter-spacing:.04em; text-transform:uppercase; }}
.brand .mark {{ width:34px; height:34px; border-radius:8px; background:var(--accent); display:grid; place-items:center; }}
header.site nav {{ margin-left:auto; display:flex; gap:1.2rem; flex-wrap:wrap; }}
header.site nav a {{ color:#c6d2dd; text-decoration:none; font-size:.95rem; }} header.site nav a:hover {{ color:#fff; }}
.notice {{ background:#7a1420; color:#fff; border-radius:var(--radius); padding:.9rem 1.2rem; margin:0 0 1.4rem; font-size:.97rem; line-height:1.5; }}
.notice b {{ letter-spacing:.02em; }}
.crumbs {{ font-size:.82rem; color:var(--muted); margin:1.3rem 0 .4rem; }} .crumbs a {{ color:var(--muted); }}
.section-label {{ text-transform:uppercase; letter-spacing:.07em; font-size:.74rem; font-weight:700; color:var(--accent-deep); margin:0 0 .3rem; }}
.article-header {{ max-width:860px; margin-bottom:1.6rem; }}
.article-header h1 {{ font-size:clamp(1.7rem,3.6vw,2.3rem); margin:.3rem 0 .6rem; }}
.authors {{ display:flex; flex-wrap:wrap; gap:.4rem 1.6rem; margin:.8rem 0 0; }}
.authors span b {{ display:block; font-size:.92rem; }} .authors span small {{ color:var(--muted); font-size:.78rem; }}
.layout {{ display:grid; grid-template-columns:minmax(0,1fr) 300px; gap:2.5rem; align-items:stretch; }}
.reader {{ display:flex; gap:.5rem; flex-wrap:wrap; font-size:.8rem; margin:0 0 1rem; align-items:center; color:var(--muted); }}
.reader button {{ font:inherit; padding:.2rem .6rem; border:1px solid var(--rule); background:var(--bg-alt); color:var(--ink); border-radius:6px; cursor:pointer; }}
.reader button.on {{ background:var(--accent); color:#fff; border-color:var(--accent); }}
.abstract h2, .lay h2, .fulltext > h2 {{ font-size:1.35rem; margin:0 0 .6rem; }}
.lay {{ margin-top:1.6rem; }} .keywords {{ color:var(--ink-soft); font-size:.92rem; }}
.btn {{ display:block; text-align:center; background:var(--accent); color:#fff !important; text-decoration:none; font-weight:700; padding:.75rem 1rem; border-radius:999px; margin-bottom:.7rem; }}
.btn:hover {{ background:var(--accent-dark); }} .btn.alt {{ background:var(--accent-soft); color:var(--accent-deep) !important; }}
aside .box {{ margin-bottom:1.5rem; }}
aside h4 {{ font-family:var(--sans); text-transform:uppercase; letter-spacing:.08em; font-size:.74rem; color:var(--muted); margin:0 0 .35rem; }}
aside dl {{ margin:0; font-size:.92rem; }} aside dt {{ text-transform:uppercase; font-size:.7rem; letter-spacing:.07em; color:var(--muted); margin-top:.7rem; font-weight:600; }} aside dd {{ margin:0; }}
.toc-float {{ position:sticky; top:84px; max-height:calc(100vh - 104px); overflow-y:auto; }}
.content {{ min-width:0; }}
.toc ul {{ list-style:none; padding:0; margin:0; font-size:.86rem; line-height:1.35; }}
.toc li {{ margin:.25rem 0; }} .toc-group {{ font-weight:700; text-transform:uppercase; font-size:.7rem; letter-spacing:.06em; color:var(--accent-deep); margin-top:.9rem !important; }}
.toc-item a {{ text-decoration:none; color:var(--ink-soft); display:block; padding-left:.6rem; border-left:2px solid var(--rule); }} .toc-item a:hover {{ color:var(--accent-dark); border-color:var(--accent); }}
.sevgrid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:.4rem; text-align:center; }}
.sevgrid div {{ background:var(--bg-alt); border:1px solid var(--rule); border-radius:8px; padding:.4rem 0; }} .sevgrid b {{ display:block; font-size:1.25rem; font-family:var(--serif); }} .sevgrid small {{ color:var(--muted); font-size:.7rem; }}
.fulltext {{ margin-top:2.2rem; border-top:1px solid var(--rule); padding-top:1.4rem; }}
.table-wrap {{ overflow-x:auto; margin:1rem 0; }}
table {{ border-collapse:collapse; width:100%; font-size:.9rem; line-height:1.45; }}
th,td {{ border-bottom:1px solid var(--rule); padding:.5rem .6rem; text-align:left; vertical-align:top; }}
th {{ background:var(--bg-alt); font-weight:600; }}
table.overview {{ font-size:.82rem; min-width:1000px; }} table.overview td.num {{ text-align:center; font-variant-numeric:tabular-nums; }}
table.overview td.target a, table.overview td a {{ word-break:break-all; }} table.overview td.summ {{ min-width:340px; }}
table.overview tr.group-start td {{ border-top:3px solid #b9c4cf; }} table.overview tr.total td {{ font-weight:700; background:var(--bg-alt); }}
.paper-info {{ display:block; margin-top:.4rem; font:inherit; font-size:.75rem; padding:.1rem .55rem; border:1px solid var(--rule); border-radius:999px; background:var(--accent-soft); color:var(--accent-deep); cursor:pointer; }}
section.report {{ margin:2.6rem 0; padding-top:1.4rem; border-top:1px solid var(--rule); }}
section.report h3.report-title {{ font-size:1.5rem; margin:.1rem 0 .3rem; }}
.meta {{ color:var(--muted); font-size:.85rem; margin:.2rem 0 1rem; }}
.codex-comparison {{ background:var(--accent-soft); border-left:3px solid var(--accent); border-radius:0 var(--radius) var(--radius) 0;
  padding:.85rem 1rem; margin:0 0 1.25rem; }}
.codex-comparison h4 {{ margin:0; font-family:var(--sans); font-size:1.04rem; }}
.codex-comparison p {{ margin:.5rem 0 0; }}
.codex-comparison strong {{ display:block; font-size:.92em; }}
.report-body h1 {{ font-size:1.25rem; }} .report-body h2 {{ font-size:1.15rem; margin-top:1.6rem; }} .report-body h3 {{ font-size:1.02rem; margin-top:1.3rem; }}
.report-body code {{ font-size:.84em; background:var(--bg-alt); padding:.05em .3em; border-radius:4px; }}
.report-body pre {{ background:var(--bg-alt); padding:.8rem; border-radius:8px; overflow-x:auto; }} .report-body pre code {{ background:none; padding:0; }}
.report-body table {{ display:block; overflow-x:auto; }} .report-body blockquote {{ border-left:3px solid var(--rule); margin:1rem 0; padding-left:1rem; color:var(--ink-soft); }}
.fulltext-body {{ font-family:var(--body-font); font-size:var(--fs); }} .fulltext-body[data-width=narrow] :is(.report-body,.codex-comparison) {{ max-width:540px; }} .fulltext-body[data-width=normal] :is(.report-body,.codex-comparison) {{ max-width:760px; }}
.fulltext-body[data-width=narrow] .report-body, .fulltext-body[data-width=normal] .report-body {{ margin-left:0; }}
footer {{ background:var(--dark); color:#c6d2dd; margin-top:3rem; padding:2rem 0; font-size:.9rem; }} footer a {{ color:#fff; }}
.modal {{ position:fixed; inset:0; z-index:100; display:none; align-items:center; justify-content:center; background:rgba(16,25,35,.55); padding:20px; }} .modal.show {{ display:flex; }}
.modal-box {{ position:relative; background:var(--bg); border-radius:var(--radius); max-width:720px; max-height:84vh; overflow:auto; padding:1.8rem 2rem; box-shadow:var(--shadow); }}
.modal-close {{ position:absolute; top:10px; right:12px; border:1px solid var(--rule); background:var(--bg-alt); color:var(--ink); border-radius:50%; width:32px; height:32px; cursor:pointer; }}
@media (max-width:900px) {{ .layout {{ grid-template-columns:1fr; }} .toc-float {{ position:static; max-height:none; }} aside {{ order:-1; }} }}
</style>
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="#top"><span class="mark"><svg width="20" height="20" viewBox="0 0 64 64"><path d="M15 34 L27 46 L49 20" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></span>ReproHack</a>
  <nav><a href="#abstract">Abstract</a><a href="#overview">Overview</a><a href="#reports">Reports</a><a href="https://github.com/replicationresearch/reprohack">GitHub</a><a href="https://www.replicationresearch.org/">Replication Research</a></nav>
</div></header>
<main class="wrap" id="top">
<p class="crumbs"><a href="https://www.replicationresearch.org/">Replication Research</a> / ReproHack Münster 2026 / Reproducibility checks</p>
<div class="article-header">
  <p class="section-label">Reproducibility checks (AI-assisted)</p>
  <h1>ReproHack Münster: Reproducibility Checks of Nine Published Papers</h1>
  <div class="authors"><span><b>ReproAI</b><small>AI-assisted audit engine (REPRO_STANDARDS v1)</small></span>
  <span><b>ReproHack participants</b><small>Teams in six disciplinary groups</small></span></div>
</div>
<div class="layout">
<div class="content">
  <div class="reader" aria-label="Reader view">Reader view:
    <button data-font="sans" class="on">Sans</button><button data-font="serif">Serif</button> &middot;
    <button data-width="normal" class="on">Normal width</button><button data-width="wide">Wide</button> &middot;
    <button data-theme="light" class="on">Light</button><button data-theme="dark">Dark</button></div>
  <div class="notice" role="note"><b>AI-generated checks.</b> The reports on this page are AI-generated checks of numerical reproducibility. They form the basis of the ReproHack event.</div>
  <div class="abstract" id="abstract"><h2>Abstract</h2><p>{ABSTRACT}</p>
  <p class="keywords"><b>Keywords:</b> computational reproducibility, ReproHack, AI-assisted auditing, robustness checks</p></div>
  <div class="lay"><h2>Lay Summary</h2><p>{LAY}</p></div>
  <div class="fulltext fulltext-body" data-width="normal" id="fulltext">
    <h2 id="overview">Overview of all checks</h2>
    <p>Audit date: {esc(data['audit_date'])}. Severity scale: <b>P0</b> blocks reproduction of the main results; <b>P1</b> changes a main
    conclusion or makes main results unverifiable; <b>P2</b> a substantive reporting or code error that leaves conclusions intact; <b>P3</b> minor or hygiene.
    {esc(data['notes'])}</p>
    {overview}
    <h2 id="reports">Individual reports</h2>
    {SECTIONS}
  </div>
</div>
<aside><div>
  <a class="btn" href="https://github.com/replicationresearch/reprohack/tree/main/reports">Download reports (Markdown)</a>
  <a class="btn alt" href="overview_table.json">Overview table (JSON)</a>
  <div class="box"><h4>Details</h4><dl>
    <dt>Audited</dt><dd>{esc(data['audit_date'])}</dd><dt>Event</dt><dd>ReproHack Münster 2026</dd>
    <dt>Engine</dt><dd>ReproAI (REPRO_STANDARDS v1)</dd><dt>Papers</dt><dd>{done} reports</dd>
    <dt>Verification</dt><dd>Independent review and five publication-package reruns</dd></dl></div>
  <div class="box"><h4>Findings across all reports</h4>
    <div class="sevgrid">{SEVBOX}</div></div>
  </div><div class="box toc toc-float"><h4>Contents</h4>{toc_html}</div></aside>
</div></main>
<footer><div class="wrap">Part of the <a href="https://github.com/replicationresearch/reprohack">replicationresearch/reprohack</a> repository, with materials from the ReproHack Münster event and the R2 Special Issue on AI-led robustness checks. Layout inspired by <a href="https://www.replicationresearch.org/">Replication Research</a>.</div></footer>
<div id="paperModal" class="modal" role="dialog" aria-modal="true"><div class="modal-box"><button class="modal-close" onclick="closePaper()" aria-label="Close">&times;</button>
<h3 id="pm-title"></h3><p id="pm-authors" class="meta"></p><p id="pm-abstract"></p><p id="pm-doi" class="meta"></p></div></div>
<script>
var PAPERS = {PAPERS_JSON};
function showPaper(id){{var p=PAPERS[id];if(!p)return;document.getElementById('pm-title').textContent=p.title;
document.getElementById('pm-authors').textContent=(p.authors||[]).join(', ');document.getElementById('pm-abstract').textContent=p.abstract;
var d=document.getElementById('pm-doi');d.innerHTML='';if(p.doi){{var a=document.createElement('a');a.href='https://doi.org/'+p.doi;a.textContent='DOI: '+p.doi;d.appendChild(a);}}
document.getElementById('paperModal').classList.add('show');}}
function closePaper(){{document.getElementById('paperModal').classList.remove('show');}}
document.getElementById('paperModal').addEventListener('click',function(e){{if(e.target===this)closePaper();}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')closePaper();}});
(function(){{var root=document.documentElement,ft=document.getElementById('fulltext');
function set(group,btn){{document.querySelectorAll('.reader button['+group+']').forEach(function(b){{b.classList.toggle('on',b===btn);}});}}
document.querySelectorAll('.reader button').forEach(function(b){{b.addEventListener('click',function(){{
 if(b.dataset.font){{root.style.setProperty('--body-font',b.dataset.font==='serif'?'var(--serif)':'var(--sans)');set('data-font',b);}}
 if(b.dataset.width){{ft.dataset.width=b.dataset.width==='wide'?'wide':'normal';set('data-width',b);}}
 if(b.dataset.theme){{if(b.dataset.theme==='dark')root.setAttribute('data-theme','dark');else root.removeAttribute('data-theme');set('data-theme',b);}}
}});}});}})();
</script>
</body></html>
"""
with open(os.path.join(OUTDIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(doc)
print("Wrote", os.path.join(OUTDIR, "index.html"), "| reports", len(sections), "| totals", totals)
