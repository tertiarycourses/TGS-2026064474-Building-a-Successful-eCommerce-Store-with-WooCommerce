#!/usr/bin/env python3
"""Generate the AI for eCommerce (TGS-2026064474) Lesson Plan (LP) DOCX in the Tertiary house format:
cover page, Document Version Control Record, page-numbered TOC, Arial body, colour-coded schedule with an
LU column and deck slide ranges (read from slide_map.json, written by build_slides.py), page numbers.

The approved Course Proposal (CA-WSQ-2020-002216-v3) fixes the split, and the build asserts it:
    Classroom Facilitation 300 min (5 LUs x 60) · Practical 90 min (5 LUs x 18) · Assessment 90 min (PP 75 + OQ 15)
"""
import json, os, sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.table import WD_TABLE_ALIGNMENT

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
from data_labs import LABS, PP_TASKS
import version_history as VH
import prodoc

REPO = os.path.dirname(HERE); ASSETS = os.path.join(REPO, "assets")
MARK = json.load(open(os.path.join(HERE, "slide_map.json")))
BRAND = RGBColor(0x1F, 0x6F, 0xEB); GREY = RGBColor(0x55, 0x5B, 0x66); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEADER_FILL = "21201C"; TOPIC_FILL = "F6E7DF"; BREAK_FILL = "FFF4E5"; LUNCH_FILL = "FDE9D9"; ASSESS_FILL = "E8F7EE"; LAB_FILL = "E6F2F1"; ADMIN_FILL = "F3F1EB"
KIND_FILL = {"topic": TOPIC_FILL, "break": BREAK_FILL, "lunch": LUNCH_FILL, "assess": ASSESS_FILL, "admin": ADMIN_FILL, "lab": LAB_FILL}

def slides_for(text, kind):                    # shared with the FG (course_data.slide_range)
    return C.slide_range(text, kind, MARK, LABS)
def sub_slides(n):
    order = sorted(v for k, v in MARK.items() if k != "end"); v = MARK[f"s{n}"]
    e = min([s for s in order if s > v] + [MARK['end']]) - 1
    return f"{v}–{e}" if e > v else f"{v}"

doc = Document()
doc.styles["Normal"].font.name = "Arial"; doc.styles["Normal"].font.size = Pt(11)
prodoc.style_headings(doc)
prodoc.add_cover_page(doc, "LESSON PLAN", C.TITLE, C.VERSION.lstrip("v"),
                      org_logo=os.path.join(ASSETS, "tertiary-infotech-logo.png"), course_logo=None, course_code=C.COURSE_CODE)
prodoc.add_version_control(doc, VH.ROWS)
prodoc.add_toc(doc)

def H(t, l=1): return doc.add_heading(t, level=l)
def set_cell(cell, text, bold=False, size=9.5, color=None, fill=None):
    cell.text = ""; r = cell.paragraphs[0].add_run(text); r.bold = bold; r.font.size = Pt(size); r.font.name = "Arial"
    if color: r.font.color.rgb = color
    if fill: prodoc._shade_cell(cell, fill)
def bullets(items, size=10.5):
    for it in items:
        p = doc.add_paragraph(style="List Bullet"); p.add_run(it).font.size = Pt(size)
def grid(header, rows, widths, size=9.5, fills=None):
    t = doc.add_table(rows=0, cols=len(header)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hc = t.add_row().cells
    for i, h in enumerate(header): set_cell(hc[i], h, bold=True, size=size + 0.5, color=WHITE, fill=HEADER_FILL)
    for c in hc:                                    # never strand a header row at a page foot
        for para in c.paragraphs: para.paragraph_format.keep_with_next = True
    for k, r in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(r): set_cell(cells[i], str(v), bold=(i == 0), size=size, fill=(fills[k] if fills else None))
    if hasattr(prodoc, "set_widths"): prodoc.set_widths(t, widths)
    return t

cr, pp, asm = C.component_minutes()
H("Course Information", 1)
grid(["Item", "Detail"], [
    ("Course Title", C.TITLE), ("WSQ Course Reference", C.COURSE_CODE),
    ("Training Provider", f"{C.ORG}  ({C.UEN.replace('UEN: ', 'UEN ')})"),
    ("TSC Title / Code", f"{C.TSC_TITLE}  ·  {C.TSC_CODE}  (Level 4)"),
    ("Duration", f"1 training day · {cr + pp + asm} minutes (8 training hours, excluding a 1-hour lunch)"),
    ("Daily Timing", "9:30 am – 6:30 pm (1-hour lunch; tea breaks counted within training time)"),
    ("Course Components", f"Classroom Facilitation {cr / 60:.1f} h · Practical / Practicum {pp / 60:.1f} h · Assessment {asm / 60:.1f} h"),
    ("Mode", "Instructor-led classroom facilitation with hands-on Generative-AI labs on a live WordPress + WooCommerce store"),
    ("Platform", f"WordPress {C.STACK['wordpress']} + WooCommerce {C.STACK['woocommerce']} + Storefront; ChatGPT ({C.AI_TOOL_URL})"),
    ("Course Store", f"{C.STORE_NAME} — {C.STORE_TAGLINE}"),
    ("Lab Environment", f"Five demo WordPress sites — {C.LAB_SITES_RANGE} — one per learner, login at /wp-admin with "
                        f"{C.LAB_USER_RULE} / {C.LAB_PASS}; reset before each class"),
    ("Trainer", C.TRAINER)], [1.8, 4.9])

H("Learning Outcomes", 1)
p = doc.add_paragraph(); p.add_run("Terminal Learning Outcome (TLO): ").bold = True; p.add_run(C.TLO)
doc.add_paragraph("Enabling Learning Outcomes (ELOs), as approved in the Course Proposal — on completion of this course, learners will be able to:")
bullets(C.LEARNING_OUTCOMES)

H(f"Skills Framework Mapping (TSC {C.TSC_CODE} {C.TSC_TITLE})", 1)
doc.add_paragraph(C.TSC_DESC)
grid(["Code", "Ability (assessed by the Practical Performance)"], C.ABILITIES, [0.7, 6.0])
doc.add_paragraph()
grid(["Code", "Knowledge (assessed by Oral Questioning)"], C.KNOWLEDGE, [0.7, 6.0])

H("Learning Units (approved Course Proposal)", 1)
grid(["LU", "Learning unit (CP)", "Topic", "ELO", "Labs", "TSC", "Minutes"],
     [(u["lu"], u["title"], f"{u['topics'][0]} — {C.TOPICS[u['topics'][0] - 1]['title']}", u["elo"],
       ", ".join(str(l) for l in u["labs"]), ", ".join(u["codes"]), "60 + 18") for u in C.LUS],
     [0.45, 1.6, 1.55, 0.75, 0.5, 1.05, 0.85], size=9)
p = doc.add_paragraph(); r = p.add_run(
    "Each LU's 60 classroom minutes include its topic time plus its share of the welcome, attendance, briefing and tea-break "
    "time (85 min across the day). The 18 hands-on minutes per LU are exactly the lab rows below; the build asserts both.")
r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GREY

H("Topics and Sub-topics", 1)
doc.add_paragraph("Each topic is one Course Proposal learning unit. Its sub-topics are the CP topic list, in CP order; the sub-topics "
                  "marked 'Added' carry the Generative-AI content of this course. The AI column is what each sub-topic adds to the "
                  "Harbour & Co store.")
rows_ = []; fills_ = []
for tp in C.TOPICS:
    rows_.append((f"T{tp['num']}", f"Topic {tp['num']} — {tp['title']}  ({tp['lu']} · {tp['elo']} · {tp['codes']})", "", "", "")); fills_.append(TOPIC_FILL)
    for st in tp["subtopics"]:
        labs_ = "".join(f"  → Lab {n}" for n in st["labs"])
        rows_.append((st["n"], st["title"], "CP" if st["cp"] else "Added", st["ai"] + labs_, sub_slides(st["n"]))); fills_.append(None)
grid(["#", "Sub-topic", "Source", "AI angle / lab", "Slides"], rows_, [0.5, 2.6, 0.6, 2.3, 0.7], size=8.5, fills=fills_)

H("Assessment", 1)
bullets([C.ASSESSMENT["practical"], C.ASSESSMENT["oral"],
         "Format: open book — course slides, Learner Guide and approved materials only.",
         "Conducted at the end of the training day, after the Briefing for Assessment.",
         "Assessor-to-learner ratio (Course Proposal): 1:10 (maximum) for the PP; 1:1 for the OQ.",
         "Oral clarification of up to 5 minutes may close minor gaps; it is not counted in the assessment time.",
         C.ASSESSMENT["note"]])
grid(["PP task", "From lab", "Evidence (one screenshot)", "Abilities"],
     [(f"Task {t['n']} — {t['title']}", f"Lab {t['lab']}", t["shot"], t["codes"]) for t in PP_TASKS], [1.7, 0.6, 3.6, 0.8], size=9)

H("Course Schedule", 1)
H(f"Day 1 — {C.DAY_THEMES[1]}", 2)
rows, fills = [], []
for a, b, m, k, t, lu in C.SCHEDULE[1]:
    rows.append((f"{a}–{b}", f"{m} min", t, lu or "—", slides_for(t, k))); fills.append(KIND_FILL.get(k))
grid(["Time", "Duration", "Topic / Activity", "LU", "Resources"], rows, [0.95, 0.75, 3.35, 0.5, 1.25], size=8.5, fills=fills)
p = doc.add_paragraph(); r = p.add_run(
    f"Day 1 training time: {cr + pp + asm} minutes (8 hours), excluding the 1-hour lunch. Classroom Facilitation {cr} min · "
    f"Practical/Practicum {pp} min · Assessment {asm} min.")
r.italic = True; r.font.size = Pt(9.5); r.font.color.rgb = GREY
assert (cr, pp, asm) == (300, 90, 90)
for u in C.LUS:
    assert sum(m for _, _, m, k, _, lu in C.SCHEDULE[1] if k == "lab" and lu == u["lu"]) == 18, u["lu"]

H("Hands-On Labs — one store, one storyline", 1)
doc.add_paragraph(C.SCENARIO)
grid(["Lab", "Phase", "Title", "AI does", "You decide", "Min"],
     [(f"Lab {L['num']}", f"{L['phase']}", L["title"], L["ai"], L["human"], L["minutes"]) for L in LABS],
     [0.5, 0.4, 1.7, 1.9, 1.9, 0.4], size=8.5, fills=[LAB_FILL] * len(LABS))
doc.add_paragraph("Each lab folder (labs/lab-NN-…/) holds the instructions PDF with its Prompt Playbook page, COPY-PROMPTS.txt, "
                  "mock data, product assets and templates; labs/prompts/index.html is the offline Lab Prompts page.")

H("Facilitated Discussions", 1)
for d in C.DISCUSSIONS:
    H(f"{d['title']} ({d['mins']} min, Topic {d['topic']} · {d['knowledge']})", 3)
    doc.add_paragraph(d["brief"]); bullets(d["prompts"], 10)

H("Instructional Methods", 1)
bullets(["Lecture — trainer-led explanation of concepts with visual slides.",
         "Didactic questioning — the trainer poses questions to check and deepen understanding.",
         "Facilitated discussion — learners apply Topics 1, 3 and 5 to their own organisation.",
         "Demonstration — the trainer demonstrates each WordPress, WooCommerce and ChatGPT step before learners attempt it.",
         "Hands-on practical — learners complete Labs 1–5, one per topic, on their own demo store, using ChatGPT for every AI step."])

H("Resources Required", 1)
bullets(["Classroom with projector or large screen, whiteboard and reliable Wi-Fi; one laptop per learner with a modern browser.",
         f"A demo WordPress site per learner — {C.LAB_SITES_RANGE} — with administrator access (see Course Information).",
         "A ChatGPT account per learner (free tier works; image generation may be slower).",
         "Plugins installed during the labs: WooCommerce, Storefront theme, Harbour & Co Toolkit (labs/lab-01…/plugin/), "
         "All in One SEO, MailPoet.",
         "The labs/ folder (instructions PDFs, prompts, data, assets, templates) and labs/prompts/index.html.",
         "Trainer rehearsal: docker/ in the course repository builds the finished Harbour & Co store locally (docker compose up -d && bash setup.sh).",
         "Course slides, Learner Guide and Lesson Plan on https://lms-tms.tertiaryinfotech.com."])

prodoc.add_page_numbers(doc); prodoc.enable_update_fields(doc)
OUT = os.path.join(REPO, "courseware", f"LP-{C.SHORT_TITLE}.docx")
doc.save(OUT); print("Saved", OUT, f"  classroom={cr} practical={pp} assessment={asm}")
