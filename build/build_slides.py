#!/usr/bin/env python3
"""Build the AI for eCommerce v16 deck in the "Agentic AI Applications with Claude Code"
(TGS-2025052468) house design via ccdeck.py: ivory / charcoal canvases, terracotta accent,
Cambria headings, Calibri body, white shadowed cards with icon circles.

Content
  * Teaching slides come from the trainer-merged master (build/source/AI for eCommerce - Merged.pptx),
    read through master_map.json (extract_master.py) — titles, tiles, captions and screenshots
    are carried over and re-rendered in the new design.
  * Admin, schedule, labs, credentials and assessment slides are generated from course_data.py and
    data_labs.py, so the deck, LP, LG, labs and PP never drift.
  * Knowledge → lab: each lab follows the concept slides it applies.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
from data_labs import LABS, PP_TASKS
import ccdeck as K
from ccdeck import (cover, section, cards, rows, compare, table, image, statement, prompt, trainer, flow,
                    tip, header, card, text, rich, icon, line, circle, picture, ACC, ACC_D, TEAL, CHAR, PANEL,
                    WHITE, INK, MUTED, SOFT, LIGHT, SERIF, MONO, CODEBG)

REPO = os.path.dirname(HERE)
A = os.path.join(REPO, "assets")
DECK = os.path.join(A, "deck"); SHOT = os.path.join(A, "screenshots")
MM = {r["n"]: r for r in json.load(open(os.path.join(HERE, "master_map.json")))}
D = K.Deck(C.TITLE, C.COURSE_CODE, C.SHORT_TITLE)
MARK = {}
def mark(k): MARK[k] = D.n + 1
LAB = {L["num"]: L for L in LABS}
PHASE = {n: t for n, t, _, _ in C.PHASES}

# ------------------------------------------------------------------ master helpers
NUM = re.compile(r"^(\d{1,2}|0\d|▶|AI|WC|SEO|✓|[A-Z]{2}|p\?)$")
def _texts(n):
    ts = sorted(MM[n]["texts"], key=lambda t: (round(t["y"], 1), t["x"]))
    return [t for t in ts if not NUM.match(t["t"].strip())]
def kt(n):
    ts = _texts(n); return ts[0]["t"], ts[1]["t"]
def body(n): return _texts(n)[2:]
def pic(n, i=0):
    ps = sorted(MM[n]["pics"], key=lambda p: -p["w"] * p["h"])
    return os.path.join(DECK, ps[i]["file"])
def crop(n): return os.path.join(DECK, "crop", f"s{n:03d}.png")
def kick(k):
    return re.sub(r"TOPIC 0?(\d)", r"Topic \1", k).replace("  ", " ")

ICONMAP = [("price", "coins"), ("tax", "receipt"), ("currency", "coins"), ("pay", "wallet"), ("gateway", "wallet"),
           ("ship", "truck"), ("zone", "map"), ("pickup", "store"), ("free", "tag"), ("flat", "box"), ("order", "cart"),
           ("refund", "loop"), ("stock", "box"), ("coupon", "percent"), ("discount", "percent"), ("report", "chart"),
           ("metric", "gauge"), ("conversion", "trend"), ("traffic", "trend"), ("sales", "chart"), ("customer", "users"),
           ("dashboard", "gauge"), ("google", "search"), ("analytics", "chart"), ("search", "search"), ("seo", "search"),
           ("index", "list"), ("rank", "trend"), ("crawl", "network"), ("e-e-a-t", "shield"), ("trust", "shield"),
           ("image", "image"), ("gallery", "image"), ("categor", "folder"), ("tag", "tag"), ("attribute", "layers"),
           ("variation", "layers"), ("variable", "layers"), ("product", "shirt"), ("csv", "file"), ("import", "download"),
           ("up-sell", "trend"), ("cross", "link"), ("link", "link"), ("theme", "palette"), ("widget", "layout"),
           ("shortcode", "code"), ("php", "code"), ("mysql", "memory"), ("memory", "cpu"), ("https", "lock"),
           ("hosting", "server"), ("install", "download"), ("wordpress", "globe"), ("open source", "code"),
           ("prompt", "chat"), ("model", "brain"), ("tool", "tool"), ("ai", "sparkles"), ("connector", "plug"),
           ("aesthetic", "palette"), ("support", "users"), ("release", "calendar"), ("feature", "star"),
           ("post type", "file"), ("taxonom", "sitemap"), ("setting", "gear"), ("general", "gear"), ("visibility", "eye"),
           ("simple", "shirt"), ("grouped", "layers"), ("virtual", "cloud" if False else "globe"), ("download", "download"),
           ("external", "link"), ("pending", "clock"), ("processing", "gear"), ("completed", "check"), ("hold", "pause"),
           ("cancel", "stop"), ("failed", "alert"), ("percentage", "percent"), ("fixed", "coins"), ("actionable", "target"),
           ("comparable", "scale"), ("attributable", "link"), ("retention", "users"), ("revenue", "coins")]
CYCLE = ["sparkles", "layers", "target", "gear", "chart", "shield", "users", "bolt", "book"]
def ic_for(t, i):
    tl = t.lower()
    for k, v in ICONMAP:
        if k in tl: return v
    return CYCLE[i % len(CYCLE)]

def M_cards(n, cols=None, sub=None, tipt=None, dark=False, kicker=None, title=None, hi=()):
    k, t = kt(n); items = []
    _relabel = {"Why it matters": "What it gives you"}
    for i, b in enumerate(body(n)):
        parts = b["t"].split("\n", 1)
        if len(parts) == 2: items.append((_relabel.get(parts[0].strip(), parts[0].strip()), parts[1].strip().replace("\n", " "), ic_for(parts[0], i)))
    if not items:   # title and description in separate boxes: pair them by column
        cols_ = {}
        for b in body(n): cols_.setdefault(round(b["x"]), []).append(b)
        for i, (_, grp) in enumerate(sorted(cols_.items())):
            grp.sort(key=lambda b: b["y"])
            if len(grp) >= 2: items.append((grp[0]["t"].strip(), " ".join(g["t"].replace("\n", " ") for g in grp[1:]), ic_for(grp[0]["t"], i)))
    n_ = len(items); cols = cols or (3 if n_ in (3, 5, 6, 9) else (2 if n_ in (2, 4) else 4))
    cards(D, kicker or kick(k), title or t, items, sub=sub, cols=cols, tipt=tipt, dark=dark, hi=hi, desc_pt=13.5)

def M_image(n, caption=None, side=None, sub=None, kicker=None, title=None, path=None):
    k, t = kt(n); b = body(n)
    cap = caption if caption is not None else (min((x["t"] for x in b), key=len).replace("\n", " ") if b else None)
    image(D, kicker or kick(k), title or t, path or pic(n), caption=cap, side=side, sub=sub)

def M_crop(n, caption=None, kicker=None, title=None, sub=None):
    k, t = kt(n); image(D, kicker or kick(k), title or t, crop(n), caption=caption, sub=sub)

def pics_row(kicker, title, paths, labels, sub=None, caption=None):
    s = D.new(); header(D, s, kicker, title, sub)
    n = len(paths); top = 2.45 if sub else 1.95; bot = 6.25 if caption else 6.75; gap = 0.3; cw = (12.1 - gap * (n - 1)) / n
    for i, (pth, lab) in enumerate(zip(paths, labels)):
        x = 0.6 + i * (cw + gap)
        circle(s, x, top, 0.46, ACC); text(s, x, top, 0.46, 0.46, str(i + 1), 15, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x + 0.56, top - 0.02, cw - 0.6, 0.55, lab, 14, INK, bold=True, font=SERIF, anchor="m", minpt=10)
        picture(s, pth, x + 0.08, top + 0.7, maxw=cw - 0.16, maxh=bot - top - 0.8)
    if caption: tip(D, s, caption, y=6.35, label="▸")
    return s

def lab_steps_notes(s, L):
    notes = s.notes_slide.notes_text_frame
    notes.text = f"Lab {L['num']} — {L['title']}  ({L['minutes']} min). Full steps: labs/{L['slug']}/LAB-{L['num']:02d}-Instructions.pdf\n" + \
        "\n".join(f"{i}. {st['title']} — {st.get('where', '')}" for i, st in enumerate(L["steps"], 1))

# ------------------------------------------------------------------ lab block (knowledge → lab)
def lab_block(L, shots=()):
    kick_ = f"Topic {L['topic']} · Lab {L['num']} · Phase {L['phase']}"
    mark(f"lab{L['num']}")
    s = D.new(); header(D, s, kick_, f"Lab {L['num']} — {L['title']}", L["hook"])
    top = 2.45
    card(s, 0.6, top, 6.3, 4.3, fill=CHAR); icon(s, L["icon"], 0.9, top + 0.3, 0.6)
    text(s, 1.65, top + 0.32, 5.0, 0.56, "The business scenario", 18, WHITE, bold=True, font=SERIF, anchor="m")
    text(s, 0.9, top + 1.1, 5.75, 3.05, L["scenario"], 14, SOFT, minpt=9.5, lh=1.2)
    card(s, 7.1, top, 5.6, 2.55, fill=WHITE)
    text(s, 7.35, top + 0.18, 5.1, 0.4, "You will deliver", 16, INK, bold=True, font=SERIF)
    text(s, 7.35, top + 0.62, 5.15, 1.85, "\n".join("✓  " + d for d in L["deliverables"]), 12, MUTED, minpt=8.5, lh=1.12)
    card(s, 7.1, top + 2.72, 5.6, 1.58, fill=WHITE)
    rich(s, 7.35, top + 2.8, 5.15, 1.45, [
        [("AI does  ", dict(color=ACC, bold=True, size=11)), (L["ai"], dict(color=MUTED, size=11))],
        [("You decide  ", dict(color=ACC, bold=True, size=11)), (L["human"], dict(color=MUTED, size=11))],
        [("Time  ", dict(color=ACC, bold=True, size=11)), (f"{L['minutes']} min  ·  {L['lo']}", dict(color=MUTED, size=11))]], size=11, space=2)
    lab_steps_notes(s, L)
    # flow
    st_ = L["flow"]; s = D.new(dark=True)
    header(D, s, kick_, f"Lab {L['num']} — How it runs", "Orange cards are you; dark cards are the AI. Nothing goes live without you.")
    n = len(st_); gap = 0.18; cw = (12.1 - gap * (n - 1)) / n; top = 2.55; ch = 3.4
    for i, (ic, t, d, who) in enumerate(st_):
        x = 0.6 + i * (cw + gap); human = who == "human"
        card(s, x, top, cw, ch, fill=ACC_D if human else PANEL, shadow=False)
        text(s, x + 0.2, top + 0.15, cw - 0.4, 0.3, ("YOU" if human else "AI") + f"  ·  STEP {i + 1}", 9.5, WHITE if human else ACC, bold=True, autofit=False)
        icon(s, ic, x + 0.2, top + 0.55, 0.52, fill=WHITE if human else ACC, glyph=ACC_D if human else WHITE)
        text(s, x + 0.2, top + 1.18, cw - 0.35, 0.62, t, 14, WHITE, bold=True, font=SERIF, minpt=10)
        text(s, x + 0.2, top + 1.8, cw - 0.35, ch - 1.9, d, 12.5, LIGHT if human else SOFT, minpt=8.5)
        if i < n - 1: line(s, x + cw + 0.01, top + ch / 2, x + cw + gap - 0.01, top + ch / 2, ACC, 1.75, arrow=True)
    rich(s, 0.6, 6.25, 12.1, 0.5, [[("Checkpoint  ", dict(color=ACC, bold=True, size=13)), (L["check"], dict(color=SOFT, size=13))]])
    # steps table
    table(D, kick_, f"Lab {L['num']} — The Steps", ["#", "Step", "Where"],
          [(str(i), st["title"] + ("  [AI prompt]" if st.get("prompt") else ""), st.get("where", ""))
           for i, st in enumerate(L["steps"], 1)], colw=[0.5, 6.6, 5.0], size=11,
          tipt=f"Full instructions, values and the Prompt Playbook: labs/{L['slug']}/LAB-{L['num']:02d}-Instructions.pdf")
    # prompts (copy-ready)
    for i, st in [(i, st) for i, st in enumerate(L["steps"], 1) if st.get("prompt")][:3]:
        if len(st["prompt"]) > 820:
            s = prompt(D, kick_, f"Step {i} · {st['title']}", st["prompt"], label="PROMPT  ·  copy from labs/prompts/index.html or COPY-PROMPTS.txt")
        else:
            prompt(D, kick_, f"Step {i} · {st['title']}", st["prompt"],
                   side=[("chat", "Paste into", "ChatGPT — attach data/brand-brief.txt first"),
                         ("check", "Expect", st.get("expect", "An answer you can check against the brief.")),
                         ("hand", "You decide", L["human"])],
                   label="PROMPT  ·  copy from labs/prompts/index.html or COPY-PROMPTS.txt")
    for path, title, cap in shots:
        image(D, kick_, title, path, caption=cap)
    pp = [t for t in PP_TASKS if t["lab"] == L["num"]]
    rows(D, kick_, f"Lab {L['num']} — Checkpoint", [("check", "Verify", v) for v in L["verify"][:3]] +
         [("rocket", "Stretch challenge", L["challenge"])] +
         [("clipboard", f"PP Task {t['n']} uses this lab", t["shot"]) for t in pp], dark=True)

# ====================================================================== ADMIN
mark("admin")
cover(D, f"WSQ Course Code: {C.COURSE_CODE}", C.TITLE, f"Version {C.VERSION.lstrip('v')}  ·  {C.VERSION_DATE}",
      f"Conducted by {C.ORG}\n{C.UEN}",
      "www.tertiarycourses.com.sg   |   enquiry@tertiaryinfotech.com   |   +65 6100 0613",
      logo=os.path.join(A, "tertiary-infotech-logo.png"))
_cov = D.prs.slides[0]
card(_cov, 2.05, 0.42, 1.9, 0.82, fill="7F54B3", shadow=False)       # course badge (from the master cover)
text(_cov, 2.05, 0.42, 1.9, 0.82, "WooCommerce\n+ Generative AI", 12, WHITE, bold=True, align="c", anchor="m", autofit=False)
s = D.new(); header(D, s, "Housekeeping · TRAQOM · SSG", "Digital Attendance (Mandatory)")
card(s, 0.6, 1.95, 7.6, 3.6); icon(s, "phone", 0.95, 2.25, 0.62)
text(s, 1.8, 2.3, 6.2, 0.5, "Attendance is mandatory for SSG funding.", 17, INK, bold=True, font=SERIF)
text(s, 0.95, 3.1, 7.0, 2.3, "Take the AM, PM and Assessment digital attendance on the training day.\nScan the SSG QR code shown by your trainer with your phone camera, then submit.\nThe TRAQOM survey and Assessment attendance are taken before the assessment.", 15, MUTED, lh=1.3)
card(s, 8.6, 1.95, 4.1, 3.6, fill=CHAR)
text(s, 8.6, 2.35, 4.1, 0.5, "Minimum", 20, SOFT, font=SERIF, align="c", autofit=False)
text(s, 8.6, 2.85, 4.1, 1.2, "75%", 60, ACC, bold=True, font=SERIF, align="c", autofit=False)
text(s, 8.6, 4.2, 4.1, 0.6, "attendance required", 18, SOFT, font=SERIF, align="c", autofit=False)
trainer(D, "Your trainer", "Patrick Foo", "Certified trainer and\ncourseware developer",
        [("grad", "Qualifications", "ACTA / ACLP / DDDLP"),
         ("star", "Expertise", "AI (Claude, Gemini, ChatGPT), WordPress web design, WooCommerce and Shopify eCommerce, Xero, Search and Generative Engine Optimisation"),
         ("briefcase", "Experience", "Over 20 years across the industries above"),
         ("mail", "Contact", "WhatsApp 9817 3260  ·  patrick@businessonlinecentre.com")])
trainer(D, "Your trainer", "Dr. Alfred Ang", "Principal Trainer\nTertiary Infotech Academy",
        [("briefcase", "Role", "Principal Trainer, Tertiary Infotech Academy Pte Ltd"),
         ("star", "Expertise", "eCommerce, WordPress and WooCommerce content management systems, applied AI"),
         ("grad", "Delivers", "WSQ courses on eCommerce, web development, digital marketing and data analytics"),
         ("building", "Founder", "Founder and lead instructor at Tertiary Infotech / Tertiary Courses")])
s = D.new(dark=True); header(D, s, "Ice-breaker", "Let's Know Each Other", "One minute each — then we build a fashion store together.")
for i, (ic, t) in enumerate([("user", "Your name and role"), ("store", "Your experience with WordPress or online selling"),
                             ("sparkles", "How you use AI today"), ("shirt", "One product you would sell online")]):
    x = 0.6 + i * 3.08; card(s, x, 2.7, 2.9, 2.6, fill=PANEL, shadow=False)
    icon(s, ic, x + 1.12, 3.0, 0.66); text(s, x + 0.2, 3.9, 2.5, 1.2, t, 15, WHITE, bold=True, font=SERIF, align="c")
cards(D, "Housekeeping", "Ground Rules", [
    ("Phones on silent", "Step out quietly for calls.", "phone"), ("Participate actively", "No question is too small.", "chat"),
    ("Mutual respect", "Agree to disagree.", "handshake"), ("Be punctual", "Return from breaks on time.", "clock"),
    ("75% attendance", "Required for funding eligibility.", "check"), ("Stay hands-on", "Build along in every lab.", "tool")], cols=3, bottom=5.9)
cards(D, "Before we start", "Prerequisite", [
    ("Basic WordPress", C.PREREQUISITE, "globe"),
    ("Comfortable with a browser", "You can find your way round the WordPress admin and upload an image.", "layout"),
    ("A ChatGPT account", "A free account works; image generation may be slower on the free tier.", "chat")], cols=3, bottom=5.4)
s = D.new(); header(D, s, "Course portal", "Login to LMS and Download Course Material")
picture(s, os.path.join(A, "lms-tms-login.png"), 1.9, 1.95, maxw=9.5, maxh=4.6)
tip(D, s, "https://lms-tms.tertiaryinfotech.com  →  sign in with your registered email + OTP  →  this course  →  slides, Learner Guide and labs.", y=6.6, label="▸")
table(D, "Skills Framework", "Skills Framework — TSC", ["Field", "Value"],
      [("TSC title", C.TSC_TITLE), ("TSC code", C.TSC_CODE), ("Sector", C.TSC_SECTOR), ("Proficiency", "Level 4"), ("Description", C.TSC_DESC)],
      colw=[2.4, 9.7], size=13)
table(D, "What this course develops", "TSC Abilities — Assessed by the Practical Performance", ["Code", "Ability"],
      [(c, t) for c, t in C.ABILITIES], colw=[1.2, 10.9], size=14)
table(D, "What this course develops", "TSC Knowledge — Assessed by Oral Questioning", ["Code", "Knowledge"],
      [(c, t) for c, t in C.KNOWLEDGE], colw=[1.2, 10.9], size=14)
cards(D, "What you'll achieve", "Learning Outcomes", [
    (lo.split(":")[0] + " · " + ["Set up and monitor", "Edit and curate", "Maintain content", "Payments & shipping", "Manage issues", "Manage performance"][i],
     lo.split(": ", 1)[1], ["shield", "pen", "layers", "truck", "alert", "chart"][i]) for i, lo in enumerate(C.LEARNING_OUTCOMES)], cols=3, desc_pt=13)
table(D, "Approved Course Proposal", "Learning Units, Topics and Labs", ["LU", "Learning unit", "Topics", "Labs", "TSC"],
      [(u["lu"], u["title"], ", ".join(f"T{t}" for t in u["topics"]), ", ".join(f"Lab {l}" for l in u["labs"]), ", ".join(u["codes"])) for u in C.LUS] +
      [("Assess", "Practical Performance 75 min + Oral Questioning 15 min", "—", "PP tasks 1–8", "A1–A6 · K1–K7")],
      colw=[0.9, 4.4, 1.6, 2.2, 3.0], size=13, sub="Each LU: 60 min classroom + 18 min hands-on, per the approved Course Proposal.")
s = D.new(); header(D, s, "Seven topics · one day · seven labs", "Course Outline")
for i, tp in enumerate(C.TOPICS):
    y = 1.9 + i * 0.68; dk = tp["num"] in (1, 7)
    card(s, 0.6, y, 12.1, 0.58, fill=CHAR if dk else WHITE)
    circle(s, 0.72, y + 0.07, 0.44, ACC); text(s, 0.72, y + 0.07, 0.44, 0.44, str(tp["num"]), 14, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    text(s, 1.35, y + 0.02, 4.6, 0.54, tp["title"], 14.5, WHITE if dk else INK, bold=True, font=SERIF, anchor="m", minpt=11)
    text(s, 6.0, y + 0.02, 5.4, 0.54, tp["subtitle"], 11, SOFT if dk else MUTED, anchor="m", minpt=8.5)
    text(s, 11.45, y + 0.02, 1.2, 0.54, tp["lu"], 11, ACC, bold=True, align="r", anchor="m", autofit=False)
def _short(t):   # session label for the slide: topic name, or the activity up to its first ';' — never cut mid-word
    if t.startswith("Topic") and ":" in t: return t.split(":")[0]
    return t.split(";")[0].split(" — ")[0] if t.startswith("Practical") or t.startswith("Oral") else t.split(";")[0]
_sched = [(f"{a}–{b}", _short(t), lu or "—") for a, b, m, k, t, lu in C.SCHEDULE[1]]
_lunch = next(i for i, r in enumerate(C.SCHEDULE[1]) if r[3] == "lunch")
table(D, "Schedule · Day 1 · morning", "Lesson Plan — Day 1 (9:30am – 12:30pm)", ["Time", "Session", "LU"], _sched[:_lunch + 1], colw=[1.9, 9.3, 0.9], size=12)
table(D, "Schedule · Day 1 · afternoon", "Lesson Plan — Day 1 (1:30pm – 6:30pm)", ["Time", "Session", "LU"], _sched[_lunch + 1:], colw=[1.9, 9.3, 0.9], size=11.5,
      tipt="Each LU: 60 min classroom + 18 min hands-on. Assessment: PP 75 min + OQ 15 min.")
s = D.new(dark=True); header(D, s, "The course scenario", "Meet Harbour & Co", "A Singapore fashion label — the store every lab builds. All data is synthetic.")
for i, (ic, t, d) in enumerate([("shirt", "City wear for the tropics", "Linen shirts, polos, tees, skirts, trousers, bags — breathable for 32°C, sharp at 20°C."),
                                ("store", "Studio at 71 Ayer Rajah Crescent", "Founder Rachel Lim sells in person. Today she sells online."),
                                ("rocket", "Launch: the Resort Linen Drop", "Four new-season pieces · RESORT15 for 15% off · 14 days."),
                                ("shield", "Rules that matter", "S$ inclusive of 9% GST · no unprovable claims · Rachel approves anything public.")]):
    r, c = divmod(i, 2); x = 0.6 + c * 6.15; y = 2.55 + r * 2.05
    card(s, x, y, 5.95, 1.85, fill=PANEL, shadow=False); icon(s, ic, x + 0.28, y + 0.3, 0.6)
    text(s, x + 1.08, y + 0.28, 4.7, 0.5, t, 17, WHITE, bold=True, font=SERIF)
    text(s, x + 1.08, y + 0.82, 4.65, 0.95, d, 13, SOFT)
s = D.new(); header(D, s, "Hands-on · one storyline", "Seven Labs, One Fashion Store", "Set up with GenAI → get found in search → get customers.")
ph_x = {1: (0.6, 5), 2: (0.6, 1), 3: (0.6, 1)}
for i, L in enumerate(LABS):
    col = i if i < 5 else i - 5; row = 0 if i < 5 else 1
    x = 0.6 + col * 2.46 if row == 0 else 0.6 + (col) * 6.15; w = 2.3 if row == 0 else 5.95
    y = 2.55 if row == 0 else 4.85; dk = L["phase"] > 1
    card(s, x, y, w, 1.95, fill=CHAR if dk else WHITE)
    text(s, x + 0.18, y + 0.14, w - 0.3, 0.3, f"LAB {L['num']}  ·  PHASE {L['phase']}", 10, ACC, bold=True, autofit=False)
    icon(s, L["icon"], x + 0.18, y + 0.5, 0.48, fill=ACC if dk else TEAL)
    text(s, x + 0.18, y + 1.05, w - 0.35, 0.55, L["short"], 14, WHITE if dk else INK, bold=True, font=SERIF, minpt=10)
    text(s, x + 0.18, y + 1.55, w - 0.35, 0.35, PHASE[L["phase"]], 9.5, SOFT if dk else MUTED, minpt=8)
s = D.new(); header(D, s, "Hands-on lab environment · tertiarytraining.com", "Your Demo WordPress Site and Login",
                    "The trainer assigns ONE site per learner. Sites are wiped and re-imaged before every class — experiment freely.")
gt = s.shapes.add_table(6, 4, K.Inches(0.6), K.Inches(2.45), K.Inches(12.1), K.Inches(3.4)).table
for j, w in enumerate([1.2, 4.6, 4.3, 2.0]): gt.columns[j].width = K.Inches(w)
for i, row in enumerate([("Site", "Login page", "Username", "Password")] + [(a, b, c, C.LAB_PASS) for a, b, c in C.LAB_LOGINS]):
    for j, v in enumerate(row):
        c = gt.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = K.rgb(CHAR if i == 0 else (WHITE if i % 2 else "F3F1EB"))
        tf = c.text_frame; tf.text = ""; r = tf.paragraphs[0].add_run(); r.text = v
        r.font.size = K.Pt(15 if i else 14); r.font.bold = i == 0 or j == 0; r.font.name = SERIF if i == 0 else (MONO if j else SERIF)
        r.font.color.rgb = K.rgb(WHITE if i == 0 else INK)
tip(D, s, "Your username matches your site number: wp3 → training3@tertiaryinfotech.com. Never use these sites for a real shop.", y=6.2, label="TIP")
s = D.new(); header(D, s, "Hands-on · your lab kit", "Every Lab Has Its Own Folder", "labs/lab-NN-…/ — instructions PDF, prompts, mock data, product assets, templates.")
picture(s, os.path.join(SHOT, "lab-prompts-page.png"), 0.7, 2.5, maxw=6.4, maxh=4.25)
for i, (ic, t, d) in enumerate([("file", "LAB-NN-Instructions.pdf", "Steps, values, logins, plugins — and a Prompt Playbook page: step → prompt → step → prompt."),
                                ("chat", "COPY-PROMPTS.txt + prompts page", "labs/prompts/index.html — click Copy, paste into ChatGPT. Works offline."),
                                ("folder", "data/ · assets/ · templates/", "Brand brief, CSV catalogue, product images and copy, homepage and policy templates."),
                                ("plug", "plugin/ (Lab 1)", "The Harbour & Co Toolkit WordPress plugin — brand styles and block patterns.")]):
    y = 2.5 + i * 1.08; icon(s, ic, 7.5, y, 0.52)
    text(s, 8.18, y - 0.04, 4.6, 0.38, t, 15, INK, bold=True, font=SERIF)
    text(s, 8.18, y + 0.34, 4.6, 0.7, d, 11.5, MUTED, minpt=9)
mark("briefing")
cards(D, "Before you begin", "Briefing for Assessment", [
    ("Clear your space", "Phones and other materials under the table or on the floor.", "inbox"),
    ("No recording", "No photos or recording of assessment scripts.", "camera"),
    ("Open book", "Slides, Learner Guide and approved materials only.", "book"),
    ("Work individually", "No discussion during the assessment.", "user"),
    ("Manage your time", "Practical Performance 75 min, then Oral Questioning 15 min.", "clock"),
    ("Appeals", "An appeal process is available if you disagree with the outcome.", "scale")], cols=3, bottom=5.9)
s = D.new(); header(D, s, "Assessment · 90 minutes · end of day", "Assessment & Funding")
card(s, 0.6, 1.95, 6.0, 4.6); icon(s, "clipboard", 0.9, 2.25, 0.6)
text(s, 1.65, 2.3, 4.7, 0.5, "Final Assessment", 19, INK, bold=True, font=SERIF)
text(s, 0.95, 3.15, 5.4, 3.2, "•  " + C.ASSESSMENT["practical"] + "\n•  " + C.ASSESSMENT["oral"] + "\n•  Allowed: slides, Learner Guide, approved materials\n•  Appeal process available", 13.5, MUTED, lh=1.25)
card(s, 6.85, 1.95, 5.85, 4.6, fill=CHAR); icon(s, "coins", 7.15, 2.25, 0.6)
text(s, 7.9, 2.3, 4.6, 0.5, "Criteria for Funding", 19, WHITE, bold=True, font=SERIF)
text(s, 7.2, 3.15, 5.3, 3.2, "Minimum 75% attendance\nBased on SSG digital attendance records.\n\nAssessed as 'Competent'\nComplete both the PP and the OQ.\n\nDigital attendance\nAM, PM and Assessment attendance must all be taken.", 14, SOFT, lh=1.2)
ASSESS_FLOW = [("clipboard", "TRAQOM", "Scan the TRAQOM QR code on the LMS and complete the survey."),
               ("phone", "Attendance", "Take the Assessment digital attendance (SSG QR)."),
               ("camera", "Practical Performance", "Eight screenshot tasks from your labs — 75 min, open book."),
               ("chat", "Oral Questioning", "1:1 with your assessor — 15 min, open book."),
               ("send", "Submit & sign", "Upload your PP document to the LMS; sign the Assessment Summary Record.")]
flow(D, "On assessment day", "Assessment Flow", ASSESS_FLOW, sub="Follow these five steps in order.")

# ====================================================================== SECTION 1 — Topic 1 AI
mark("t1")
section(D, "Section 1 · Topic 1", "AI for WordPress and WooCommerce", ["Choosing an AI tool", "Model tiers", "Effective prompts", "WordPress AI Connectors", "AI features in the editor"],
        sub="The AI toolkit you use in every lab.")
M_cards(29)
tb = [[c.replace("Most seamless if", "Easiest if") for c in r] for r in MM[30]["tables"][0]]
table(D, "Topic 1 · Choosing a tool", "ChatGPT, Gemini or Claude?", tb[0], tb[1:], colw=[1.8, 3.4, 3.4, 3.5], size=10.5)
cards(D, "Topic 1 · Choosing a tool", "Which Tool for Which Job", [
    ("ChatGPT — best for content creation", "An all-in-one Swiss Army knife that handles images, voice chat, web searching and everyday broad assistance.", "chat"),
    ("Gemini — best for SEO / GEO work", "Use it within Google Workspace (Gmail, Docs, Drive), or to upload and summarise massive files, PDFs or videos.", "search"),
    ("Claude — best for detailed, complex work", "Choose it when the priority is writing quality, nuanced editing, long-form content or serious software engineering.", "pen")],
    cols=3, tipt="In this course's labs we use ChatGPT for copy and images — swap in Gemini or Claude if your company prefers.")
tb = MM[32]["tables"][0]
table(D, "Topic 1 · Choosing a tool", "Models — Claude vs Gemini vs ChatGPT / Codex", tb[0], tb[1:], colw=[1.8, 2.6, 2.4, 2.6, 2.7], size=14,
      tipt="Ordered from least to most powerful — match the model tier to the task.")
tb = [[c.replace("B2S SaaS", "B2B SaaS") for c in r] for r in MM[33]["tables"][0]]
table(D, "Topic 1 · Prompting", "Structure of an Effective Prompt", tb[0], tb[1:], colw=[2.4, 4.3, 5.4], size=11.5,
      tipt="Role · Context · Task · Constraint · Output — every lab prompt in this course uses this shape.")
b = body(34)
prompt(D, "Topic 1 · Prompting in practice", "Prompt to Generate a Replacement About Us Page",
       b[0]["t"].split("\n", 1)[-1].replace("https://wc00.wptrainingsg.com", "https://wp1.tertiarytraining.com"),
       side=[("sparkles", "Reply from AI", b[1]["t"].split("\n", 1)[-1][:260]), ("eyecheck", "Why it works", "Role, the live site, the audience, E-E-A-T and the brand look are all in the prompt.")])
M_image(34, caption="The AI's About Us concept, built from the store's existing typeface, colours and catalogue.", title="What the AI Produced")
image(D, "Topic 1 · WordPress AI connectors", "Using WordPress AI Connectors", pic(35),
      side=[("gear", "Settings > Connectors", "Core WordPress from version 7.0 — your API keys live here, shared across plugins."),
            ("plug", "Choose the provider", "Anthropic (Claude), Google (Gemini, Imagen) or OpenAI (GPT, DALL·E)."),
            ("download", "Install the connector", "Each provider installs as a small plugin."),
            ("key", "Create an API key", "From the AI platform — next two slides use Google AI Studio.")],
      caption="Verified on WordPress 7.1.4: Settings > Connectors lists Anthropic, Google and OpenAI plus 'Install the AI plugin'.")
M_crop(36, caption="https://aistudio.google.com/app/api-keys — log in with a Google account, Create API key, name it, pick or create a project.")
M_crop(37, caption="Copy the key, paste it into the connector, Save, and check for 'Connected'. Two new plugins appear: AI and AI Provider for Google.")
M_image(38, side=[("gear", "Settings > AI", "Turn features on or off for your site."),
                  ("image", "Image generation and editing", "Create featured images from a prompt."),
                  ("eyecheck", "Editor experiments", "Alt text generation, content classification."),
                  ("pen", "Editorial notes", "Suggested updates while you write.")], caption="")
M_crop(39, caption="Pages > Add New, then try the AI Generate and Title suggestion tools.")
tb = [[c.replace("seamlessly", "smoothly") for c in r] for r in MM[40]["tables"][0]]
table(D, "Topic 1 · Choosing a tool", "WordPress “AI Provider for Google” vs Google Gemini", tb[0], tb[1:], colw=[1.8, 5.1, 5.2], size=10)
b = body(41)
prompt(D, "Topic 1 · Points to note", "WordPress.org's Official AI Plugin and WooCommerce",
       "// Enable Gutenberg / Block Editor for WooCommerce Products\nadd_filter( 'use_block_editor_for_post_type',\n    'enable_block_editor_for_woocommerce', 10, 2 );\nfunction enable_block_editor_for_woocommerce( $can_edit, $post_type ) {\n    if ( 'product' === $post_type ) { $can_edit = true; }\n    return $can_edit;\n}",
       side=[("puzzle", "The catch", "The official AI plugin draws its toolbar in the block editor; WooCommerce products still default to the classic editor."),
             ("plug", "No code needed today", "The Harbour & Co Toolkit plugin (Lab 1) has this as a tick box: Settings > Harbour & Co."),
             ("alert", "Trade-off", "Product screens look different in the block editor — the labs use the classic product editor.")],
       label="PHP  ·  what the toolkit plugin switches on for you")
cards(D, "Topic 1 · Your AI co-worker", "The Brand Brief Goes Into Every Prompt", [
    ("Attach it once per chat", "labs/…/data/brand-brief.txt — voice, colours, promises, banned claims.", "file"),
    ("Role + context + task", "Every lab prompt names a role, gives the brief, and asks for one job.", "chat"),
    ("Constraints stop drift", "British spelling, S$ incl. 9% GST, no invented reviews or sustainability claims.", "shield"),
    ("You are the editor", "AI drafts; you check every fact against the spec before it goes live.", "eyecheck")], cols=4,
    tipt="The single rule of this course: AI writes the first draft, a human approves anything public.")

# ====================================================================== SECTION 2 — WooCommerce
mark("t2")
section(D, "Section 2 · Topics 2–6", "WooCommerce", ["Store setup", "Products", "Payments & shipping", "Sales", "Performance"])
section(D, "Topic 2", "Overview of WooCommerce CMS", ["What WooCommerce is", "Installing it", "Setup wizard", "Themes & widgets", "Settings, currency & tax"])
M_image(44, caption="WooCommerce is an open-source, fully customisable eCommerce platform built on WordPress.")
M_cards(45, cols=3)
M_cards(46)
M_image(47); M_image(48)
M_cards(49, cols=3, title="Start with WooCommerce in Six Steps")
M_cards(50)
flow(D, "Topic 2 · Install", "Install WooCommerce on WordPress — Step by Step", [
    ("login", "Log in", "Your demo site /wp-admin with your training login."),
    ("search", "Find the plugin", "Plugins > Add Plugin > search 'WooCommerce' — author Automattic."),
    ("download", "Install & activate", "Install Now, then Activate. The setup wizard opens."),
    ("store", "Run the wizard", "Set up my store → describe yourself → store name, industry, location."),
    ("palette", "Theme + settings", "Storefront theme, then currency and tax settings.")],
    sub=f"Verified on WordPress {C.STACK['wordpress']} with WooCommerce {C.STACK['woocommerce']}.",
    tipt="On 'Get a boost with our free features' click Skip this step — Harbour & Co adds its own plugins.")
M_image(51, caption="Plugins > Add Plugin > search 'WooCommerce' by Automattic > Install Now > Activate.")
table(D, "Topic 2 · Install", "The Setup Wizard, Screen by Screen — for Harbour & Co", ["Screen", "What it asks", "Harbour & Co answer"],
      [("Welcome to Woo!", "Set up my store / Skip guided setup", "Set up my store"),
       ("Which one of these best describes you?", "Just starting · Already selling · Setting up for a client", "I'm already selling (in person, at the studio)"),
       ("Tell us a bit about your store", "Store name · Industry · Location · Email", "Harbour & Co · Clothing and accessories · Singapore"),
       ("Get a boost with our free features", "PayPal, Jetpack, Pinterest, Klaviyo, Google, Snapchat, Reddit", "Skip this step"),
       ("WooCommerce > Home", "Task list: products, payments, shipping, tax, appearance", "Continue in Settings (Lab 1, steps 4–5)")],
      colw=[3.2, 4.6, 4.3], size=12.5)
M_image(52); M_image(53)
M_cards(54, title=None)
M_image(55); M_image(56)
M_cards(57)
M_cards(58)
for n in (59, 60, 61, 62): M_image(n)
M_cards(63)
M_image(64)
M_cards(65)
for n in (66, 67, 68): M_image(n)
M_cards(69)
table(D, "Topic 2 · Harbour & Co settings", "Singapore Dollars and 9% GST — the Settings That Matter", ["Setting", "Where", "Harbour & Co value", "Why"],
      [("Currency", "Settings > General", "Singapore dollar — shown as S$ by the toolkit", "WooCommerce's SGD symbol is a plain $"),
       ("Default customer location", "Settings > General", "Shop country/region", "Unknown visitors otherwise see prices without GST"),
       ("Prices entered with tax", "Settings > Tax", "Yes — inclusive", "Every product price already contains GST"),
       ("Standard rate", "Tax > Standard rates", "SG · 9% · GST", "Singapore GST rate since 1 Jan 2024"),
       ("Shipping cost", "Shipping > zone > Flat rate", "4.59, taxable", "Shipping costs are entered excluding tax: 4.59 + 9% = S$5.00")],
      colw=[2.4, 2.6, 3.4, 3.7], size=12, tipt="Every row here was checked on a live WooCommerce 11 store before it went on this slide.")
cards(D, "Topic 2 · WordPress templates with AI", "Three Ways AI Output Becomes a WordPress Page", [
    ("Custom HTML block", "Paste the AI's HTML + CSS into one block. Fast, exact, but edited as code.", "code"),
    ("Block patterns", "Reusable designed sections — the toolkit adds Hero, Collections, New arrivals, Trust bar, Policy links.", "layout"),
    ("Paste Markdown", "Paste AI Markdown into the editor: # headings and lists turn into real blocks.", "pen")], cols=3,
    tipt="Lab 1 uses the first two: the AI-written homepage in a Custom HTML block, plus the live New arrivals pattern.")
image(D, "Topic 2 · What you'll build", "The Harbour & Co Homepage — AI-Designed, Live on WooCommerce", os.path.join(SHOT, "harbour-home.png"),
      caption="Built in the docker test store from the Lab 1 template and the toolkit plugin — your version will differ.")
lab_block(LAB[1], shots=[(crop(73), "What the Settings Look Like", "Store address, Singapore dollar currency and the GST standard rate; Daniel Koh as Shop manager.")])
b = body(74)
cards(D, "Topic 2 · Discussion · 15 min", "Discussion — Content Management Policies for Your Store",
      [(f"Question {i + 1}", q, "chat") for i, q in enumerate(C.DISCUSSIONS[0]["prompts"])], cols=2, sub=C.DISCUSSIONS[0]["brief"], dark=True,
      tipt="Produce: " + C.DISCUSSIONS[0]["output"])

# ---------------- Topic 3
mark("t3")
section(D, "Topic 3", "Manage Products on WooCommerce Store", ["Product types", "AI product photos & copy", "Variations", "Categories, tags & attributes", "Up-sells & CSV import"])
M_cards(76)
M_cards(77)
for n in (78, 79, 80, 81, 82): M_image(n)
M_cards(83)
cards(D, "Topic 3 · AI product content", "Prompt the Photo, Then Fact-Check the Copy", [
    ("Photo prompt", "Square 1:1 · flat lay from above · sand linen background · soft daylight · no text, no logos, no people.", "camera"),
    ("Copy prompt", "Only facts from the spec sheet · short ≤ 30 words · long: hook, Fabric & fit, Size guide, Care.", "pen"),
    ("Fact-check", "Delete 'cooling', 'eco-friendly', 'luxurious' — anything the spec cannot prove.", "eyecheck"),
    ("Alt text", "Plain description for screen readers and image search: colour + product + setting.", "image")], cols=4,
    tipt="A product shoot costs time and money; an AI flat lay takes a minute. The facts still come from you.")
lab_block(LAB[2], shots=[(os.path.join(SHOT, "harbour-product.png"), "What Done Looks Like", "Product photo, short description, S$ price, stock and the Apparel > Shirts breadcrumb.")])
mark("t3b")
for n in (86, 87, 88): M_image(n)
M_cards(89, cols=3, title="Creating a Variable Product")
M_cards(92)
for n in (93, 94, 95, 96): M_image(n)
compare(D, "Topic 3 · Raising order value", "Up-Sells, Cross-Sells and Related Products",
        ("Up-sells & cross-sells — you choose", "trend", ["Up-sells: on the PRODUCT page, recommended INSTEAD of this item, usually higher value",
                                                         "Cross-sells: in the CART, complementary to what's being bought",
                                                         "Harbour & Co: T-shirt up-sells the polo; cross-sells the cap and tote"]),
        ("Related products — automatic", "link", ["Shown on the PRODUCT page", "Chosen AUTOMATICALLY from shared categories or tags",
                                                 "You influence them by how you categorise and tag"]))
for n in (98, 99, 100): M_image(n)
M_cards(101)
for n in (102, 103, 104, 105, 106, 107): M_image(n)
cards(D, "Topic 3 · AI catalogue", "From WhatsApp Notes to an Import-Ready CSV", [
    ("Give the exact headers", "Type, SKU, Name, Published, Short description, Regular price, Sale price, Categories, Tags, In stock?, Stock, Weight (kg).", "list"),
    ("Spell out the rules", "Categories with ' > ' · weight in kg · no S$ sign · quote fields with commas.", "gear"),
    ("Check before import", "SKU, price, sale price and stock against the notes — the importer will not.", "eyecheck"),
    ("First import: create", "Leave 'Update existing products' unticked — that option skips SKUs not yet in the store.", "download")], cols=4)
lab_block(LAB[3], shots=[(os.path.join(SHOT, "harbour-products-admin.png"), "What Done Looks Like", "CSV-imported products, the polo's S$39.90 – S$41.90 range, and Apparel > Shirts / Bottoms / Outerwear."),
                         (os.path.join(SHOT, "harbour-shop.png"), "The Catalogue on the Storefront", "Twelve products with starter images — replace them with your AI photos.")])

# ---------------- Topic 4
mark("t4")
section(D, "Topic 4", "Manage Payments and Shipping", ["Store policies", "Payment methods", "Gateways", "Shipping zones", "Flat rate, free & pickup"])
M_cards(111)
M_image(112)
M_cards(113)
for n in (114, 115, 116): M_image(n)
M_cards(117, cols=3, title="How Shipping Is Structured")
M_cards(118)
for n in (119, 120, 121): M_image(n)
cards(D, "Topic 4 · Store policies", "Four Pages Customers Read Before They Pay", [
    ("Privacy Policy", "Singapore PDPA 2012: what you collect, why, who it goes to, retention, access & correction, DPO contact.", "lock"),
    ("Returns & Refunds", "Days, condition, sale items, faulty items, refund timing.", "loop"),
    ("Shipping & Delivery", "Where, cost, free threshold, days, pickup hours.", "truck"),
    ("Payment Methods", "PayNow / bank transfer, pay at pickup, cards — and what happens to unpaid orders.", "wallet")], cols=4,
    tipt="AI drafts are not legal advice. Every number must match the checkout, and the owner signs off.")
lab_block(LAB[4], shots=[(os.path.join(SHOT, "harbour-checkout.png"), "What Done Looks Like", "Flat rate S$5.00, studio pickup, PayNow or bank transfer, and the Terms / Privacy notice at checkout.")])
cards(D, "Topic 4 · Discussion · 15 min", C.DISCUSSIONS[1]["title"],
      [(f"Question {i + 1}", q, "chat") for i, q in enumerate(C.DISCUSSIONS[1]["prompts"])], cols=2, sub=C.DISCUSSIONS[1]["brief"], dark=True,
      tipt="Produce: " + C.DISCUSSIONS[1]["output"])

# ---------------- Topic 5
mark("t5")
section(D, "Topic 5", "Manage Sales on WooCommerce Store", ["Orders & statuses", "Editing orders", "Refunds & restocking", "Coupons", "AI customer replies"])
M_cards(126)
M_image(127)
M_cards(128, cols=4)
for n in (129, 130, 131, 132): M_image(n)
M_cards(133)
for n in (134, 135, 136, 137, 138): M_image(n)
M_cards(139)
cards(D, "Topic 5 · AI customer care", "AI Drafts the Reply. You Check the Number and Press Send.", [
    ("Give it the facts", "The order, the complaint, the decision you have already made.", "file"),
    ("Constrain the tone", "Apologise once, exact refund figure, timing, no bribes, under 120 words.", "chat"),
    ("Check the maths", "Tote S$24.90 less its share of WELCOME10 = S$22.41 — WooCommerce shows the same.", "coins"),
    ("Send from the order", "Order notes → Note to customer: emailed and kept on the record.", "send")], cols=4)
lab_block(LAB[5], shots=[(os.path.join(SHOT, "harbour-order-refund.png"), "What Done Looks Like", "WELCOME10 applied, the tote refunded with restock, and the note to the customer on the order.")])

# ---------------- Topic 6
mark("t6")
section(D, "Topic 6", "Manage WooCommerce Performance", ["Reports & Analytics", "Customer & stock reports", "Dashboard widgets", "eCommerce metrics", "Google Analytics"])
M_cards(143)
for n in (144, 145, 146, 147, 148): M_image(n)
M_cards(149)
M_cards(150)
for n in (151, 152, 153, 154, 155, 156): M_image(n)
cards(D, "Topic 6 · Discussion · 15 min", C.DISCUSSIONS[2]["title"],
      [(f"Question {i + 1}", q, "chat") for i, q in enumerate(C.DISCUSSIONS[2]["prompts"])], cols=2, sub=C.DISCUSSIONS[2]["brief"], dark=True,
      tipt="Produce: " + C.DISCUSSIONS[2]["output"])

# ====================================================================== SECTION 3 — SEO + marketing
mark("t7")
section(D, "Section 3 · Topic 7", "SEO in the Age of AI Search", ["How search works", "SEO, AEO & GEO", "E-E-A-T", "AI for SEO", "On-page SEO"],
        sub="Then the payoff: a campaign that measures itself.")
M_cards(162)
image(D, "Topic 7 · Search landscape", "How a Search Engine Works", pic(163),
      side=[("network", "Crawling", "Discovering and scanning websites"), ("list", "Indexing", "Analysing and storing information"),
            ("trend", "Ranking", "Evaluating and ranking content"), ("send", "Serving", "Delivering results to users")])
M_crop(164, title="Modern Search Engine Results Page")
cards(D, "Topic 7 · Search landscape", "AI Overview, AI Mode and Position Zero", [
    ("AI Overview", "An AI-composed answer at the top of results, citing only a handful of selected sources.", "sparkles"),
    ("AI Mode", "A fully conversational search experience that replaces the results list entirely.", "chat"),
    ("Position Zero", "Winning a citation inside AI Overviews is the new position zero — the highest-value placement on the page.", "target")], cols=3)
M_cards(166)
cards(D, "Topic 7 · Search landscape", "How SEO, AEO and GEO Interact", [
    ("SEO", "Earns crawlability, indexation and authority: the raw material AI systems draw from.", "search"),
    ("AEO", "Structures content so machines can efficiently extract and display direct answers.", "list"),
    ("GEO", "Builds the reputation signals that make AI recommend you by name.", "sparkles")], cols=3,
    sub="The foundation discipline: it starts with SEO, and everything else builds on it.", tipt="One integrated effort. Three visibility outcomes.")
b = body(168)
image(D, "Topic 7 · Search landscape", "Beyond the Results Page — Rich Snippets", pic(168),
      side=[("star", "They stand out", "Some results look different and catch the eye more than the plain blue line."),
            ("layers", "More information", "Rich snippets take more space and show extra helpful details."),
            ("map", "Example", "Extra links, address and opening hours.")])
compare(D, "Topic 7 · Search landscape", "AEO — Answer Engine Optimization",
        ("Benefits", "thumbs", ["Massive visibility and more brand awareness", "Positions you as an authority on the subject",
                                "Google shows the featured snippet above the #1 listing (Position #0)"]),
        ("Disadvantage", "alert", ["The question is answered directly on the results page", "No need to click the blue link — click-through falls",
                                   "Optimise anyway: answer clearly, in bullets, under clear headings, on content that already ranks"]),
        sub="New searches seek answers to problems — 'How to …?'", tipt="This strategy is called AEO — Answer Engine Optimization.")
image(D, "Topic 7 · Search landscape", "GEO — Generative Engine Optimization", pic(170),
      side=[("sparkles", "AI Overview", "Google's AI synthesises several web sources into one conversational answer at the top."),
            ("trend", "The impact", "Fewer clicks for everyone not cited — being one of the cited sources is what counts.")])
M_crop(171, title="AI Overview vs AI Mode")
image(D, "Topic 7 · Search landscape", "GEO — Adapting to AI Search", pic(172),
      side=[("book", "In-depth, helpful content", "Answer the whole question, not a keyword."),
            ("user", "First-hand experience", "Complex topics that need a unique perspective."),
            ("shield", "Strong E-E-A-T", "Show who wrote it and why they know.")],
      caption="Adapting means doubling down on SEO fundamentals — this is Generative Engine Optimization (GEO).")
image(D, "Topic 7 · E-E-A-T", "Experience, Expertise, Authoritativeness, Trustworthiness", pic(173),
      side=[("user", "Feature real people", "A visible author byline with a photo and a short bio on advice-driven content."),
            ("camera", "Show first-hand experience", "Original images, case studies and testimonials — not generic stock content.")],
      caption="E-E-A-T is the framework Google's human Search Quality Raters use to judge a site's quality and credibility.")
compare(D, "Topic 7 · E-E-A-T", "Building Authoritativeness and Trustworthiness",
        ("Authoritativeness", "medal", ["Earn quality backlinks with unique, high-value content", "Highlight mentions: an 'As Seen On' section",
                                        "Consistent public profiles: LinkedIn, Google Business Profile, directories"]),
        ("Trustworthiness", "shield", ["Secure the site with HTTPS", "Make About Us, Contact and Policies easy to find (Lab 4)",
                                       "Show genuine Google reviews and testimonials"]))
cards(D, "Topic 7 · AI for SEO", "Using AI Tools for SEO — Part 1", [
    ("Define the OBJECTIVE", "Informational (posts) · Transactional (products, services) · Navigational (brand, location).\nExample: a landing page for linen shirts to rank for Harbour & Co in Singapore.", "target"),
    ("Specify TARGET KEYWORDS", "Short-tail buying keywords · search volume · high relevance, low competition.", "search"),
    ("Identify INTENT and AUDIENCE", "Consumers, B2B or SMEs — and the problem they are trying to solve.\nExample: busy office workers who commute in the heat.", "users")], cols=3,
    sub="Guide the model towards search intent, ranking factors and your business goals.")
cards(D, "Topic 7 · AI for SEO", "Using AI Tools for SEO — Part 2", [
    ("Define CONTENT TYPE and STRUCTURE", "Search engines favour structure.\nExample: 1,000 words with H1, H2, H3 headings and an FAQ.", "list"),
    ("Optimise ON-PAGE requirements", "Meta titles and descriptions, image alt text, URL and internal links.", "gear"),
    ("Include E-E-A-T factors", "Improves credibility and ranking potential.", "shield")], cols=3)
b = body(177)
s = D.new(); header(D, s, "Topic 7 · AI for SEO", "Using Gemini to Find Keywords")
card(s, 0.6, 1.9, 12.1, 1.1, fill=CODEBG)
text(s, 0.85, 1.98, 11.6, 0.95, b[0]["t"].split("\n", 1)[-1], 12.5, "F1EDE4", font=MONO, cw=0.62)
res = [x["t"].split("\n") for x in b[2:10]]
for i, r in enumerate(res):
    rr, cc = divmod(i, 2); x = 0.6 + cc * 6.1; y = 3.2 + rr * 0.86
    card(s, x, y, 5.95, 0.76); text(s, x + 0.2, y + 0.04, 5.6, 0.36, r[0], 13, INK, bold=True, font=SERIF, minpt=10)
    text(s, x + 0.2, y + 0.4, 5.6, 0.34, r[1] if len(r) > 1 else "", 11, MUTED, minpt=8.5)
image(D, "Topic 7 · On-page SEO", "Page Title / Meta Title", pic(178),
      side=[("code", "The <title> tag", "Tells users and search engines what the page is about; sits in the <head>."),
            ("star", "The most important meta tag", "It is your tagline on the results page — unique for every page."),
            ("gauge", "Length", "Roughly 50–60 characters — AIOSEO measures it in pixels (600).")])
cards(D, "Topic 7 · On-page SEO", "Meta Titles: Your First Impression Everywhere", [
    ("Seen first", "The clickable headline in search results is also the first label AI systems read.", "eye"),
    ("Example", "Linen Summer Shirt Singapore | Harbour & Co — keyword first, brand second, under 60 characters.", "tag"),
    ("The rules", "Lead with the primary keyword · ~60 characters · every page unique.", "list")], cols=3)
b = body(180)
image(D, "Topic 7 · On-page SEO", "Example: Asking AI for a Page Title", pic(180),
      side=[("search", "Primary keyword", "'Hatha Yoga Classes' is the core service searched; 'Singapore' is essential for local SEO."),
            ("users", "User intent and appeal", "'Beginner Friendly & All Levels' answers 'Is Hatha yoga good for beginners?'"),
            ("gauge", "Length", "Kept close to the 60-character limit.")],
      caption="PROMPT  Please provide a keyworded SEO title for a Hatha yoga class and justify the result")
M_image(181, caption="Check the counter: keep titles at roughly 50–60 characters.")
image(D, "Topic 7 · On-page SEO", "Meta Description", pic(182),
      side=[("file", "A summary of the page", "A sentence or two — Google may use it as the snippet."),
            ("code", "Where it lives", "Like <title>, inside the page's <head>."),
            ("gauge", "Length", "Roughly 155–160 characters.")])
cards(D, "Topic 7 · On-page SEO", "Meta Descriptions: The Pitch Below the Title", [
    ("The format", "~155 characters. State the value, include the keyword naturally, end with a reason to act.", "pen"),
    ("Click-through, not ranking", "Not a ranking factor, but a click-through factor — it earns the click from a lower position.", "trend"),
    ("AI reads it too", "AI systems read descriptions when summarising what a page offers.", "sparkles")], cols=3)
image(D, "Topic 7 · On-page SEO", "Example: Meta Description in All in One SEO", os.path.join(SHOT, "harbour-aioseo.png"),
      caption=f"AIOSEO {C.STACK['aioseo']} on the Harbour & Co test store: SERP Preview, Product Title (pixels) and Meta Description (characters).")
M_image(185, caption="Each piece of content needs its own unique URL — the URL appears below the page title.")
M_cards(186, cols=2)
M_crop(187, caption="AI cannot crawl your site — use your SEO plugin's sitemap (AIOSEO: /sitemap.xml), then submit it in Search Console.")
M_cards(188)
M_image(189)
cards(D, "Topic 7 · Lab 6 setup", "Keyword → Page → Meta → Alt Text", [
    ("One keyword per page", "Two pages chasing the same phrase compete with each other.", "target"),
    ("AI estimates, you decide", "ChatGPT cannot see live search volumes — treat its numbers as guesses.", "eyecheck"),
    ("Apply in AIOSEO", "Appearance tab: Product Title + Meta Description · Optimization tab: Focus Keyphrase.", "gear"),
    ("Alt text everywhere", "Describe colour, product and setting in ≤ 125 characters.", "image")], cols=4)
lab_block(LAB[6], shots=[(os.path.join(SHOT, "harbour-aioseo.png"), "What Done Looks Like", "A keyword-led title and description in the SERP Preview, inside the length guides.")])
mark("mkt")
section(D, "Phase 3 · Digital marketing", "One Campaign, Three Channels, Measured", ["Social posts", "Newsletter", "Campaign coupon", "UTM links", "Analytics"],
        sub="The Resort Linen Drop: AI writes, you approve, the numbers decide.")
cards(D, "Digital marketing with GenAI", "What Each Channel Needs from the AI", [
    ("Instagram", "Product first, ≤ 150 words, 5 hashtags incl. #HarbourResortLinen, a 1080 × 1080 image with clear space.", "camera"),
    ("Facebook", "≤ 90 words, the offer once, the tracked link.", "users"),
    ("Newsletter (MailPoet)", "Subject ≤ 45 characters, preheader ≤ 90, four products, one button.", "mail"),
    ("No tricks", "No fake scarcity, no invented reviews, no claims the brief cannot prove.", "shield")], cols=4)
table(D, "Digital marketing with GenAI", "UTM Tags + a Coupon = Proof of What Sold", ["Piece", "Value", "Shows up in"],
      [("utm_source", "instagram · facebook · newsletter", "Order > Order attribution: Source"),
       ("utm_medium", "social · email", "Order attribution: medium"),
       ("utm_campaign", "resort-linen", "Order attribution: campaign"),
       ("Coupon", "RESORT15 — 15% off four pieces, 14 days, one per customer", "Analytics > Coupons"),
       ("Test order", "Open the tagged link in a NEW private window, then buy", "Analytics > Orders, the order screen")],
      colw=[2.0, 5.3, 4.8], size=13, tipt="Verified on WooCommerce 11: an order placed via the tagged link stored utm_source = instagram.")
lab_block(LAB[7], shots=[(os.path.join(SHOT, "harbour-social-post.png"), "The Post Rachel Approves", "templates/social-post-mockup.html — load your AI image, paste the caption, screenshot it."),
                         (os.path.join(SHOT, "harbour-analytics-coupons.png"), "Reading the Results", "Analytics > Coupons: RESORT15 and WELCOME10 with orders and amount discounted. Click Update now if empty.")])

# ====================================================================== CLOSE
mark("wrap")
section(D, "Wrap-up", "Course Summary & Next Steps", ["What you achieved", "Practice exam", "Assessment", "Digital attendance"])
cards(D, "Learning outcomes", "What You Achieved", [
    ("LO1 · Set up and monitor", "Installed WooCommerce, set S$ and GST, applied a theme and an AI homepage, set roles.", "shield"),
    ("LO2 · Edit and curate", "Published a product with an AI photo and fact-checked AI copy.", "pen"),
    ("LO3 · Maintain content", "Imported an AI-built CSV, built variations and linked products.", "layers"),
    ("LO4 · Payments & shipping", "Published AI-drafted policies and a checkout that keeps them.", "truck"),
    ("LO5 · Manage issues", "Ran orders, a restocked refund and an AI-drafted customer reply.", "alert"),
    ("LO6 · Manage performance", "Wrote the SEO, launched a tracked campaign and read the numbers.", "chart")], cols=3, desc_pt=13)
rows(D, "After today", "Your Next Steps", [
    ("store", "Keep building", "Rebuild the store at home with docker/ in the course repo — the same plugins and data."),
    ("rocket", "Launch one real product", "Price it with GST, shoot it with AI, take one real order."),
    ("book", "Revisit the labs", "Every lab folder has the PDF, the prompts and the data to repeat it.")], dark=True)
cards(D, "Continue your learning", "Recommended Courses", [(t, d, ic) for (t, d), ic in zip(C.RECOMMENDED, ["search", "mail", "globe", "megaphone"])], cols=4)
s = D.new(); header(D, s, "Test yourself", "Practice Exam", "Sharpen your readiness before the final assessment.")
for i, (ic, t, d) in enumerate([("globe", "Open the portal", "https://exams.tertiaryinfotech.com"),
                                ("clock", "Time yourself", "Attempt it under exam conditions."),
                                ("book", "Review", "Read every explanation; revisit the matching lab.")]):
    x = 0.6 + i * 4.1; card(s, x, 2.6, 3.9, 3.2); icon(s, ic, x + 0.3, 2.9, 0.62)
    text(s, x + 0.3, 3.75, 3.3, 0.5, t, 18, INK, bold=True, font=SERIF); text(s, x + 0.3, 4.35, 3.3, 1.3, d, 14, MUTED)
cards(D, "Summary", "Summary & Q&A", [
    ("The platform", "WooCommerce turns WordPress into a complete, customisable store.", "store"),
    ("The co-worker", "AI drafts photos, copy, CSVs, policies, SEO and campaigns.", "sparkles"),
    ("The editor", "You check every fact and approve anything public.", "eyecheck"),
    ("The commerce", "Payments and shipping are customer-experience decisions.", "wallet"),
    ("The evidence", "Coupons, UTM tags and Analytics show what actually sold.", "chart"),
    ("Over to you", "Any questions before the assessment?", "question")], cols=3)
cards(D, "We're here to help — during and after the class", "Support", [
    ("Email", "enquiry@tertiaryinfotech.com", "mail"), ("Telephone", "+65 6100 0613", "phone"), ("Website", "www.tertiarycourses.com.sg", "globe")], cols=3, bottom=4.8)
mark("assess")
s = D.new(); header(D, s, "Assessment · 90 minutes", "Final Assessment")
for i, (ic, t, d, dk) in enumerate([
        ("camera", "Practical Performance (PP) — 75 min", "Eight tasks, one screenshot each, straight from your labs: storefront, AI product page, catalogue, checkout, refunded order, SEO panel, social post, campaign analytics. Assesses A1–A6.", False),
        ("chat", "Oral Questioning (OQ) — 15 min", "Open-ended questions, 1:1 with your assessor, on K1–K7. Open book.", True)]):
    x = 0.6 + i * 6.15; card(s, x, 1.95, 5.95, 3.4, fill=CHAR if dk else WHITE); icon(s, ic, x + 0.3, 2.25, 0.6)
    text(s, x + 1.05, 2.3, 4.7, 0.5, t, 18, WHITE if dk else INK, bold=True, font=SERIF)
    text(s, x + 0.35, 3.1, 5.3, 2.1, d, 14, SOFT if dk else MUTED, lh=1.25)
tip(D, s, "Keep your demo site as it is after Lab 7 — every PP screenshot comes from it. Submit on https://lms-tms.tertiaryinfotech.com/.", y=5.7)
flow(D, "On assessment day", "Assessment Flow", ASSESS_FLOW, sub="Follow these five steps in order.")
s = D.new(dark=True); header(D, s, "TRAQOM · SSG digital attendance", "Digital Attendance & TRAQOM Survey (Mandatory)")
card(s, 0.6, 1.95, 6.0, 4.3, fill=PANEL, shadow=False); icon(s, "clipboard", 0.9, 2.25, 0.6)
text(s, 1.65, 2.3, 4.7, 0.5, "TRAQOM Survey", 18, WHITE, bold=True, font=SERIF)
text(s, 0.95, 3.15, 5.4, 2.9, "Complete the mandatory survey at https://lms-tms.tertiaryinfotech.com/ — scan the TRAQOM QR code on the LMS.", 15, SOFT, lh=1.25)
card(s, 6.85, 1.95, 5.85, 4.3, fill=PANEL, shadow=False); icon(s, "phone", 7.15, 2.25, 0.6)
text(s, 7.9, 2.3, 4.6, 0.5, "Digital Attendance", 18, WHITE, bold=True, font=SERIF)
text(s, 7.2, 3.15, 5.3, 2.9, "Take the Assessment digital attendance before you begin — scan the SSG QR code.\n\nMinimum 75% attendance is required for funding.", 15, SOFT, lh=1.25)
s = D.new(dark=True)
circle(s, 10.4, -1.6, 4.6, ACC); circle(s, 11.2, 5.2, 3.2, TEAL)
text(s, 0.9, 2.4, 10, 1.2, "Thank You!", 54, WHITE, bold=True, font=SERIF, autofit=False)
text(s, 0.9, 3.75, 10, 0.6, "You can now set up, sell from and market a WooCommerce store with Generative AI.", 18, SOFT, autofit=False)
text(s, 0.9, 6.6, 11, 0.4, "enquiry@tertiaryinfotech.com   |   +65 6100 0613   |   www.tertiarycourses.com.sg", 13, K.DIM, autofit=False)

OUT = os.path.join(REPO, "courseware", f"{C.SHORT_TITLE}-{C.VERSION}.pptx")
D.save(OUT)
mark("end")
json.dump(MARK, open(os.path.join(HERE, "slide_map.json"), "w"), indent=1)
print(f"Saved {OUT}  ({D.n} slides)")
