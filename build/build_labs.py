#!/usr/bin/env python3
"""Build labs/ from the single source (course_data + data_labs + mock_data + lab_kit).

labs/
  lab-NN-<slug>/
    LAB-NN-Instructions.pdf   printable instructions: scenario, logins, plugins, kit, steps, and the
                              Prompt Playbook page (step → prompt → step → prompt)
    COPY-PROMPTS.txt          every ChatGPT prompt, ready to copy
    data/                     mock data (brand brief, CSVs, notes)
    assets/                   product images and reference product copy
    templates/                WordPress / WooCommerce templates (homepage, policies, newsletter …)
    plugin/                   Lab 1 only — the Harbour & Co Toolkit plugin (+ .zip for upload)
  prompts/index.html          offline Lab Prompts page with Copy buttons

No Markdown files are written: the PDFs and the prompts page are the learner-facing instructions.
PDFs are printed from HTML with headless Google Chrome.
"""
import glob, html, os, shutil, subprocess, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
import mock_data as M
import lab_kit as K
import product_art as A
from data_labs import LABS, PP_TASKS

REPO = os.path.dirname(HERE)
LABS_DIR = os.path.join(REPO, "labs")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
ART = os.path.join(HERE, "art_cache")
FOOT = f"© 2026 {C.ORG} · {C.TITLE} ({C.COURSE_CODE}) · {C.VERSION} · Harbour & Co is fictional; all data is synthetic."
PHASE = {n: (t, s) for n, t, s, _ in C.PHASES}

def write(path, content, mode="w"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f: f.write(content)

def e(t): return html.escape(str(t))

# ------------------------------------------------------------------ images (cached)
def art():
    os.makedirs(ART, exist_ok=True)
    out = {}
    for p in M.CATALOGUE:
        f = os.path.join(ART, f"{p['sku']}.jpg")
        if not os.path.exists(f): A.product_image(p, f)
        out[p["sku"]] = f
    polo = M.BY_SKU["POLO-PREMIUM-001"]
    for name, col in (("POLO-PREMIUM-001-white", polo["alt_colour"]),):
        f = os.path.join(ART, f"{name}.jpg")
        if not os.path.exists(f): A.product_image(polo, f, colour=col)
        out[name] = f
    specials = {
        "harbour-co-logo.png": lambda f: A.logo(f),
        "harbour-co-logo-light.png": lambda f: A.logo(f, light=True),
        "hero-resort-linen.jpg": lambda f: A.scene(f, [(M.BY_SKU["RESORT-SHIRT-001"], None), (M.BY_SKU["TROUSER-LINEN-001"], None), (M.BY_SKU["BAG-RATTAN-001"], None)],
                                                   w=1920, h=900, title="Resort Linen", sub="Breathable city wear\nfor the tropics", dark=True),
        "social-resort-linen-1080.jpg": lambda f: A.scene(f, [(M.BY_SKU["RESORT-SHIRT-001"], None), (M.BY_SKU["BAG-RATTAN-001"], None)],
                                                          w=1080, h=1080, title=None),
        "newsletter-header.jpg": lambda f: A.scene(f, [(M.BY_SKU["LINEN-SHIRT-001"], None), (M.BY_SKU["RESORT-SHIRT-001"], None), (M.BY_SKU["TROUSER-LINEN-001"], None)],
                                                   w=1200, h=420, title="Resort Linen", sub="The new-season drop", dark=True),
    }
    for name, fn in specials.items():
        f = os.path.join(ART, name)
        if not os.path.exists(f): fn(f)
        out[name] = f
    # social image needs the words 'Resort Linen' + clear top third
    return out

# ------------------------------------------------------------------ per-lab kit
def kit(L, ld, IM):
    d = lambda *p: os.path.join(ld, *p)
    write(d("data", "brand-brief.txt"), M.BRAND_BRIEF)
    for n in L["parts"]: part_kit(n, d, IM)
    # every file the PDF lists must exist
    for rel, _ in L["kit"]:
        assert os.path.exists(d(rel.rstrip("/"))), f"lab {L['num']}: kit file missing {rel}"
    return sorted(os.path.relpath(f, ld) for f in glob.glob(os.path.join(ld, "**", "*"), recursive=True)
                  if os.path.isfile(f) and not f.endswith(".pdf") and "/plugin/harbour-co-toolkit/" not in f)

def part_kit(n, d, IM):
    """Files for one source part (the v16.2 lab numbering: 1–7)."""
    if n == 1:
        write(d("data", "store-setup-sheet.txt"), M.STORE_SETUP_SHEET)
        write(d("templates", "harbour-home.html"), K.HOME_HTML)
        write(d("templates", "harbour-about.html"), K.ABOUT_HTML)
        pdir = d("plugin", "harbour-co-toolkit")
        write(os.path.join(pdir, "harbour-co-toolkit.php"), K.PLUGIN_PHP)
        write(os.path.join(pdir, "assets", "harbour-co.css"), K.PLUGIN_CSS)
        write(os.path.join(pdir, "readme.txt"), K.PLUGIN_README)
        zp = d("plugin", "harbour-co-toolkit.zip")
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for root, _, files in os.walk(pdir):
                for fn in sorted(files):
                    full = os.path.join(root, fn)
                    z.write(full, os.path.relpath(full, d("plugin")))
        os.makedirs(d("assets", "images"), exist_ok=True)
        for name in ("harbour-co-logo.png", "harbour-co-logo-light.png", "hero-resort-linen.jpg"):
            shutil.copy(IM[name], d("assets", "images", name))
    elif n == 2:
        for sku in ("TSHIRT-CLASSIC-001", "CAP-COTTON-001"):
            p = M.BY_SKU[sku]
            write(d("data", f"product-spec-{sku}.txt"), K.product_spec(p))
            write(d("assets", "descriptions", f"{sku}.txt"), K.description_txt(p))
            os.makedirs(d("assets", "images"), exist_ok=True); shutil.copy(IM[sku], d("assets", "images", f"{sku}.jpg"))
        write(d("templates", "product-description-template.html"), K.PRODUCT_DESC_TEMPLATE)
    elif n == 3:
        write(d("data", "supplier-notes.txt"), M.SUPPLIER_NOTES)
        write(d("data", "harbour-co-products.csv"), K.catalogue_csv("core"))
        write(d("data", "harbour-co-new-season-reference.csv"), K.catalogue_csv("new"))
        write(d("data", "polo-variations.csv"), K.polo_csv())
        os.makedirs(d("assets", "images"), exist_ok=True)
        for p in M.CATALOGUE:
            shutil.copy(IM[p["sku"]], d("assets", "images", f"{p['sku']}.jpg"))
            write(d("assets", "descriptions", f"{p['sku']}.txt"), K.description_txt(p))
        shutil.copy(IM["POLO-PREMIUM-001-white"], d("assets", "images", "POLO-PREMIUM-001-white.jpg"))
    elif n == 4:
        write(d("data", "policy-facts.txt"), K.POLICY_FACTS)
        for fn, body in K.POLICIES.items(): write(d("templates", fn), body)
    elif n == 5:
        write(d("data", "customer-tan-wei-ling.txt"), K.CUSTOMER_TWL)
        write(d("data", "order-issues.csv"), "\n".join(",".join(f'"{c}"' if "," in c else c for c in r) for r in K.ORDER_ISSUES) + "\n")
        write(d("templates", "customer-replies.txt"), K.CUSTOMER_REPLIES)
    elif n == 6:
        write(d("data", "keyword-seeds.txt"), M.KEYWORD_SEEDS)
        write(d("data", "keyword-map-template.csv"), K.KEYWORD_MAP_TEMPLATE)
        write(d("data", "seo-meta-reference.csv"), K.seo_reference_csv())
        write(d("data", "product-catalogue.csv"), K.product_catalogue_csv())
    elif n == 7:
        write(d("data", "campaign-brief.txt"), M.CAMPAIGN_BRIEF)
        write(d("data", "campaign-week1.csv"), "\n".join(",".join(r) for r in K.CAMPAIGN_WEEK1) + "\n")
        write(d("templates", "social-post-mockup.html"), K.SOCIAL_MOCKUP_HTML)
        write(d("templates", "newsletter-resort-linen.html"), K.NEWSLETTER_HTML)
        write(d("templates", "social-posts-reference.txt"), K.SOCIAL_REFERENCE)
        os.makedirs(d("assets", "images"), exist_ok=True)
        for name in ("social-resort-linen-1080.jpg", "newsletter-header.jpg"):
            shutil.copy(IM[name], d("assets", "images", name))

# ------------------------------------------------------------------ text outputs
def prompts_of(L):
    return [(i, st) for i, st in enumerate(L["steps"], 1) if st.get("prompt")]

def copy_prompts(L):
    o = [f"LAB {L['num']} — {L['title']}", f"{C.TITLE} ({C.COURSE_CODE}) · paste each prompt into ChatGPT", "=" * 72, "",
         "Before the first prompt: attach data/brand-brief.txt (paperclip icon in ChatGPT).", ""]
    for k, (i, st) in enumerate(prompts_of(L), 1):
        o += [f"[PROMPT {k}] Step {i} — {st['title']}", "-" * 72, st["prompt"], ""]
    return "\n".join(o)

# ------------------------------------------------------------------ HTML
CSS = """
:root{--ink:#21201C;--muted:#6B6862;--acc:#D97757;--accd:#C2603F;--rule:#E3DFD6;--code:#2B2924;--codefg:#F1EDE4;--teal:#3A7D7B;--ivory:#FAF9F5}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:12.5px/1.5 Calibri,Carlito,-apple-system,"Segoe UI",sans-serif;background:#fff}
h1,h2,h3{font-family:Cambria,Caladea,Georgia,serif;line-height:1.2}h1{font-size:28px;margin:6px 0 8px}h2{font-size:19px;margin:22px 0 8px;break-after:avoid}h3{font-size:14.5px;margin:0 0 4px}
.k{color:var(--acc);font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin:0}
.cover{background:#21201C;color:#fff;padding:22px 26px;border-radius:14px;margin-bottom:14px;position:relative;overflow:hidden}
.cover:after{content:"";position:absolute;right:-60px;top:-60px;width:200px;height:200px;border-radius:50%;background:#D97757}
.cover h1{color:#fff;max-width:78%}.cover .meta{color:#C9C4B9;max-width:78%}.cover .k{position:relative;z-index:1}
.hook{border-left:4px solid var(--acc);padding:8px 14px;background:var(--ivory);border-radius:8px;font-size:14px}
.two{display:flex;gap:12px}.two>div{flex:1}
.card{background:var(--ivory);border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:8px 0}
.dark{background:#21201C;color:#E8E5DE;border:0}
table{border-collapse:collapse;width:100%;font-size:11.5px;margin:6px 0}th{background:#21201C;color:#fff;text-align:left}th,td{border:1px solid var(--rule);padding:5px 7px;vertical-align:top}
code{font-family:Consolas,Menlo,monospace;font-size:11px}
.step{border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:8px 0;break-inside:avoid}
.step .where{color:var(--teal);font-weight:700;font-size:11.5px}
.val{background:#F3F1EB;border-left:3px solid var(--teal);padding:6px 10px;white-space:pre-wrap;font:11px/1.45 Consolas,Menlo,monospace;margin:6px 0;border-radius:4px}
pre{background:var(--code);color:var(--codefg);padding:10px 12px;border-radius:8px;white-space:pre-wrap;overflow-wrap:anywhere;font:10.8px/1.45 Consolas,Menlo,monospace;margin:6px 0;break-inside:avoid}
.exp{color:var(--teal);font-weight:600;margin:4px 0 0}
.pb{break-before:page}
.chain{position:relative;padding-left:26px}
.chain:before{content:"";position:absolute;left:10px;top:4px;bottom:4px;width:2px;background:var(--rule)}
.node{position:relative;margin:0 0 8px;break-inside:avoid}
.node:before{content:"";position:absolute;left:-21px;top:5px;width:12px;height:12px;border-radius:50%;background:var(--teal)}
.node.ai:before{background:var(--acc)}
.badge{display:inline-block;font-size:10px;font-weight:700;letter-spacing:.06em;padding:1px 7px;border-radius:9px;color:#fff;background:var(--teal);margin-right:6px}
.node.ai .badge{background:var(--acc)}
.foot{color:var(--muted);font-size:10.5px;border-top:1px solid var(--rule);margin-top:24px;padding-top:8px}
@page{size:A4;margin:14mm 14mm 16mm}
"""

def login_table():
    rows = "".join(f"<tr><td>{s}</td><td><code>{u}</code></td><td><code>{m}</code></td><td><code>{C.LAB_PASS}</code></td></tr>" for s, u, m in C.LAB_LOGINS)
    return f"<table><tr><th>Site</th><th>Login page</th><th>Username</th><th>Password</th></tr>{rows}</table>"

def lab_html(L, files):
    ph, phs = PHASE[L["phase"]]
    prev = "" if L["num"] == 1 else f"<li>The Harbour &amp; Co store from Labs 1–{L['num'] - 1} on your demo site.</li>"
    pp_more = [t for t in PP_TASKS if t["lab"] == L["num"]]
    p = [f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>Lab {L['num']} — {e(L['title'])}</title><style>{CSS}</style></head><body>",
         f"<div class='cover'><p class='k'>{C.COURSE_CODE} · Phase {L['phase']} · {e(ph)} · Topic {L['topic']} · {L['lu']} · {L['minutes']} min</p>",
         f"<h1>Lab {L['num']} — {e(L['title'])}</h1><p class='meta'>{e(C.TITLE)} · {e(L['lo'])}</p></div>",
         f"<p class='hook'>{e(L['hook'])}</p>",
         f"<h2>The business scenario</h2><p>{e(L['scenario'])}</p>",
         "<div class='two'><div><h2>You will deliver</h2><ul>" + "".join(f"<li>{e(d)}</li>" for d in L["deliverables"]) + "</ul></div>",
         f"<div><h2>Who does what</h2><div class='card'><b style='color:#D97757'>AI does</b> — {e(L['ai'])}</div>"
         f"<div class='card dark'><b style='color:#D97757'>You decide</b> — {e(L['human'])}</div>"
         f"<p class='k' style='margin-top:8px'>Objective</p><p>{e(L['objective'])}</p></div></div>",
         "<h2>Before you start</h2><ul>"
         f"<li>Your demo WordPress site — log in at <b>/wp-admin</b> with <b>{e(C.LAB_USER_RULE)}</b> and password <b>{C.LAB_PASS}</b>.</li>"
         f"<li>ChatGPT ({e(C.AI_TOOL_URL)}) — a free account works; image generation may be slower on the free tier.</li>{prev}</ul>",
         login_table(),
         "<h3 style='margin-top:10px'>WordPress plugins and themes used</h3><table><tr><th>Plugin / theme</th><th>Where to get it</th></tr>" +
         "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>" for a, b in L["plugins"]) + "</table>",
         "<h2>In this folder</h2><table><tr><th>File</th><th>What it is</th></tr>" +
         "".join(f"<tr><td><code>{e(f)}</code></td><td>{e(d)}</td></tr>" for f, d in L["kit"]) + "</table>",
         "<h2 class='pb'>Step by step</h2>"]
    for i, st in enumerate(L["steps"], 1):
        if L["split"] and i in (1, L["split"] + 1):
            p.append(f"<h2>Part {'A' if i == 1 else 'B'} — {e(L['part_titles'][0 if i == 1 else 1])}</h2>")
        p.append(f"<div class='step'><h3>{i}. {e(st['title'])}</h3><p class='where'>{e(st.get('where', ''))}</p>")
        if st.get("body"): p.append(f"<p>{e(st['body'])}</p>")
        if st.get("value"): p.append(f"<div class='val'>{e(st['value'])}</div>")
        if st.get("prompt"): p.append(f"<p class='k'>Prompt — paste into ChatGPT</p><pre>{e(st['prompt'])}</pre>")
        if st.get("expect"): p.append(f"<p class='exp'>✓ {e(st['expect'])}</p>")
        p.append("</div>")
    # ---- Prompt Playbook: step → prompt → step → prompt
    p.append(f"<h2 class='pb'>Prompt Playbook — Step → Prompt → Step → Prompt</h2>"
             f"<p>The whole lab on one page. <span class='badge'>YOU</span> steps happen in WordPress; "
             f"<span class='badge' style='background:#D97757'>AI</span> steps are prompts you paste into ChatGPT "
             f"(copy them from <code>COPY-PROMPTS.txt</code> or the Lab Prompts page). Attach <code>data/brand-brief.txt</code> before the first prompt.</p><div class='chain'>")
    for i, st in enumerate(L["steps"], 1):
        if st.get("prompt"):
            p.append(f"<div class='node ai'><span class='badge'>AI · STEP {i}</span><b>{e(st['title'])}</b><pre>{e(st['prompt'])}</pre>"
                     + (f"<p class='exp'>✓ {e(st['expect'])}</p>" if st.get("expect") else "") + "</div>")
        else:
            p.append(f"<div class='node'><span class='badge'>YOU · STEP {i}</span><b>{e(st['title'])}</b> — <span class='where'>{e(st.get('where', ''))}</span></div>")
    p.append("</div>")
    p += [f"<h2>Checkpoint</h2><div class='card dark'>{e(L['check'])}</div>",
          "<ul>" + "".join(f"<li>☐ {e(v)}</li>" for v in L["verify"]) + "</ul>",
          "<h2>Troubleshooting</h2><table><tr><th>Symptom</th><th>Fix</th></tr>" +
          "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in L["trouble"]) + "</table>",
          f"<h2>Stretch challenge</h2><p>{e(L['challenge'])}</p>",
          "<h2>This lab in the assessment</h2>" + "".join(
              f"<div class='card'><b>PP Task {t['n']} — {e(t['title'])}</b> ({e(t['codes'])}): {e(t['shot'])}</div>" for t in pp_more),
          "<p>Keep your demo site as it is at the end of the lab — the Practical Performance asks for a screenshot of this work.</p>",
          f"<p class='foot'>{e(FOOT)}</p></body></html>"]
    return "".join(p)

def to_pdf(html_text, out_pdf):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "page.html"); write(src, html_text)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={out_pdf}", "file://" + src], check=True, capture_output=True)

def prompts_page():
    nav = "".join(f"<a href='#lab-{L['num']}'>Lab {L['num']}</a>" for L in LABS)
    secs = []
    for L in LABS:
        rel = f"../{L['slug']}"
        blocks = []
        for k, (i, st) in enumerate(prompts_of(L), 1):
            blocks.append(f"<div class='prompt'><header><div><b>Step {i} · {e(st['title'])}</b><span class='ptool'>Prompt {k} · paste into ChatGPT</span></div>"
                          f"<button class='copy' type='button'>Copy</button></header><pre>{e(st['prompt'])}</pre>"
                          + (f"<p class='exp'>✓ {e(st['expect'])}</p>" if st.get("expect") else "") + "</div>")
        steps = "".join(f"<li{' class=ai' if st.get('prompt') else ''}>{e(st['title'])}</li>" for st in L["steps"])
        ph, _ = PHASE[L["phase"]]
        secs.append(f"<section class='lab' id='lab-{L['num']}'><p class='k'>Lab {L['num']} · Phase {L['phase']}: {e(ph)} · {L['minutes']} min</p>"
                    f"<h2>{e(L['title'])}</h2><p class='hook'>{e(L['hook'])}</p>"
                    f"<p class='files'><a href='{rel}/LAB-{L['num']:02d}-Instructions.pdf'>Instructions PDF</a> · "
                    f"<a href='{rel}/COPY-PROMPTS.txt'>All prompts (.txt)</a> · <a href='{rel}/data/'>data/</a> · <a href='{rel}/templates/'>templates/</a></p>"
                    f"<details><summary>The steps (AI steps in orange)</summary><ol>{steps}</ol></details>" + "".join(blocks) +
                    f"<p class='check'><b>Checkpoint:</b> {e(L['check'])}</p><p><a href='#top'>↑ Back to labs</a></p></section>")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab Prompts | {e(C.TITLE)}</title><style>
:root{{--bg:#FAF9F5;--panel:#fff;--ink:#21201C;--muted:#6B6862;--acc:#D97757;--rule:#E3DFD6;--code:#2B2924;--codefg:#F1EDE4;--teal:#3A7D7B}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Calibri,Carlito,-apple-system,"Segoe UI",sans-serif}}
h1,h2{{font-family:Cambria,Georgia,serif;line-height:1.2}}.wrap{{max-width:920px;margin:auto;padding:24px 16px 70px}}
.k{{color:var(--acc);font-weight:700;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin:0}}.meta{{color:var(--muted)}}
.hook{{border-left:4px solid var(--acc);padding:8px 14px;background:var(--panel);border-radius:8px}}
nav{{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 0;border-bottom:1px solid var(--rule);display:flex;gap:6px;flex-wrap:wrap}}
nav a{{padding:7px 12px;border:1.5px solid var(--rule);border-radius:22px;text-decoration:none;font-weight:600;color:var(--ink)}}nav a:hover{{border-color:var(--acc)}}
.lab{{padding-top:26px}}details{{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:12px 0}}summary{{cursor:pointer;font-weight:600}}
li.ai{{color:var(--acc);font-weight:600}}
.prompt{{background:var(--panel);border:1px solid var(--rule);border-left:4px solid var(--acc);border-radius:10px;margin:0 0 14px;overflow:hidden}}
.prompt header{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px}}.ptool{{display:block;font-size:13px;color:var(--muted)}}
pre{{background:var(--code);color:var(--codefg);padding:12px 14px;border-radius:10px;white-space:pre-wrap;overflow-wrap:anywhere;font:13.5px/1.5 ui-monospace,Menlo,Consolas,monospace;margin:0 14px 12px}}
.exp{{color:var(--teal);font-weight:600;margin:0 14px 12px;font-size:14px}}
.copy{{font:inherit;font-weight:700;padding:8px 18px;min-height:40px;border:0;border-radius:8px;background:var(--acc);color:#fff;cursor:pointer;flex:none}}.copy.done{{background:var(--teal)}}
.check{{background:#21201C;color:#E8E5DE;padding:10px 14px;border-radius:10px}}a{{color:#C2603F}}
#status{{position:fixed;bottom:16px;right:16px;background:#21201C;color:#fff;padding:8px 14px;border-radius:8px;opacity:0;transition:opacity .2s}}#status.on{{opacity:1}}
</style></head><body><main class="wrap" id="top">
<p class="k">{C.COURSE_CODE} · {e(C.SHORT_TITLE)} · {C.VERSION}</p><h1>Lab Prompts — Harbour &amp; Co</h1>
<p class="meta">Five connected labs, one per topic, for one Singapore fashion label: set the store up with GenAI (Labs 1–4) → get found in search and market the launch (Lab 5).
Pick your lab, click <b>Copy</b>, paste into ChatGPT, and check every answer before it goes on your store. Works offline from the downloaded course folder.</p>
<nav aria-label="Labs">{nav}</nav>{''.join(secs)}<p class="meta" style="font-size:13px">{e(FOOT)}</p></main><div id="status" role="status" aria-live="polite"></div>
<script>
function flash(m){{var s=document.getElementById('status');s.textContent=m;s.classList.add('on');setTimeout(function(){{s.classList.remove('on')}},1400)}}
function fallback(t){{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{{document.execCommand('copy')}}catch(e){{}}a.remove()}}
document.querySelectorAll('.copy').forEach(function(b){{b.addEventListener('click',function(){{
  var t=b.closest('.prompt').querySelector('pre').innerText;
  var done=function(){{b.textContent='Copied';b.classList.add('done');flash('Copied to clipboard');setTimeout(function(){{b.textContent='Copy';b.classList.remove('done')}},1500)}};
  if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(t).then(done,function(){{fallback(t);done()}})}}else{{fallback(t);done()}}
}})}});
</script></body></html>"""

def main():
    IM = art()
    # retire the v15 flat layout: lab-NN-*.md files, labs/README.md and the shared labs/data/
    for f in glob.glob(os.path.join(LABS_DIR, "**", "*.md"), recursive=True): os.remove(f)
    if os.path.isdir(os.path.join(LABS_DIR, "data")): shutil.rmtree(os.path.join(LABS_DIR, "data"))
    keep = {L["slug"] for L in LABS} | {"prompts"}
    for dname in os.listdir(LABS_DIR):
        full = os.path.join(LABS_DIR, dname)
        if os.path.isdir(full) and dname not in keep: shutil.rmtree(full)
    for L in LABS:
        ld = os.path.join(LABS_DIR, L["slug"])
        if os.path.isdir(ld): shutil.rmtree(ld)
        os.makedirs(ld)
        files = kit(L, ld, IM)
        write(os.path.join(ld, "COPY-PROMPTS.txt"), copy_prompts(L))
        to_pdf(lab_html(L, files), os.path.join(ld, f"LAB-{L['num']:02d}-Instructions.pdf"))
        print(f"lab {L['num']} -> labs/{L['slug']}/  ({len(files)} files)")
    write(os.path.join(LABS_DIR, "prompts", "index.html"), prompts_page())
    # docker/seed/catalogue.json — the same catalogue, for the docker reference store (docker/seed/seed.php)
    import json
    keys = ("name", "sku", "type", "regular", "sale", "cat", "tags", "stock", "weight", "short", "long", "fabric",
            "fit", "care", "csv", "alt", "meta_title", "meta_desc", "keyword")
    write(os.path.join(REPO, "docker", "seed", "catalogue.json"),
          json.dumps(dict(catalogue=[{k: p.get(k, "") for k in keys} for p in M.CATALOGUE],
                          polo=M.POLO_VARIATIONS, resort=M.RESORT_SKUS), indent=1, ensure_ascii=False))
    assert not glob.glob(os.path.join(LABS_DIR, "**", "*.md"), recursive=True)
    print("labs/prompts/index.html written; no .md files under labs/")

if __name__ == "__main__":
    main()
