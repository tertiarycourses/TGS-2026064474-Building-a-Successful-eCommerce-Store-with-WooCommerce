#!/usr/bin/env python3
"""Generate the AI for eCommerce (TGS-2026064474) Learner Guide as BOTH a Markdown mirror (LG-*.md at the
repo root) and a DOCX (courseware/LG-*.docx) from one block stream, so the two never diverge.

House format: cover page, Document Version Control Record, page-numbered TOC, Arial 11pt. One section per
topic (key concepts + facilitated discussion), and before each lab its own "Key Concepts for Lab N", then the
lab: objective, scenario, deliverables, plugins, kit, full steps (values + ChatGPT prompts), the Prompt
Playbook (step → prompt), a verified screenshot of the finished result, checkpoint and troubleshooting.
"""
import os, sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
import mock_data as M
from data_labs import LABS, PP_TASKS
import version_history as VH
import prodoc

REPO = os.path.dirname(HERE); ASSETS = os.path.join(REPO, "assets"); SHOT = os.path.join(ASSETS, "screenshots")
B = []
def h1(t): B.append(("h1", t))
def h2(t): B.append(("h2", t))
def h3(t): B.append(("h3", t))
def p(t): B.append(("p", t))
def bullets(xs): B.append(("bullets", xs))
def code(t): B.append(("code", t))
def promptb(t): B.append(("prompt", t))
def note(t): B.append(("note", t))
def image(path, cap): B.append(("image", path, cap))
def table(head, rows): B.append(("table", head, rows))

LAB_CONCEPTS = {
    1: ["WooCommerce turns WordPress into a store: install the plugin, run the setup wizard, then set currency, tax and roles in WooCommerce > Settings.",
        "Prices are entered inclusive of 9% GST; set Default customer location to the shop base so every visitor sees GST-inclusive prices.",
        "AI output becomes a WordPress page three ways: a Custom HTML block, block patterns, or pasted Markdown.",
        "Roles are the permissions policy: an Administrator changes settings; a Shop manager runs products, orders and coupons."],
    2: ["A simple product carries the title, long and short descriptions, price, SKU, stock, category, tags and images.",
        "Prompt the photo with composition, background, light and what to leave out (text, logos, people).",
        "AI copy is a draft: keep only facts the spec sheet proves; delete banned or unprovable claims.",
        "Alt text describes the image for screen readers and image search."],
    3: ["Variable products carry attributes used for variations; every variation needs its own price.",
        "Categories are hierarchical (Apparel > Shirts); tags are flat; up-sells show on the product page, cross-sells in the cart.",
        "The CSV importer needs exact headers; for a first import leave 'Update existing products' unticked — it skips new SKUs.",
        "AI can turn messy notes into a CSV, but you check every SKU, price and stock figure before importing."],
    4: ["Customers read four pages before paying: Privacy (PDPA), Returns & Refunds, Shipping & Delivery, Payment Methods.",
        "Offline payments (PayNow / bank transfer, pay at pickup) hold the order until payment is confirmed.",
        "A shipping zone holds methods: flat rate, free shipping above a minimum, local pickup.",
        "Shipping costs are entered excluding tax — enter 4.59 (taxable) to charge S$5.00."],
    5: ["Order statuses: Pending payment → On hold (bank transfer) → Processing → Completed; Refunded, Cancelled, Failed.",
        "Refunds can restock items so inventory stays accurate.",
        "Coupons: percentage, fixed cart or fixed product, with minimum spend, usage limits and expiry.",
        "A Note to customer on the order emails the reply and keeps it on the record."],
    6: ["One primary keyword per page; meta title ≈ 60 characters (AIOSEO: 600 pixels), meta description ≈ 155.",
        "AI cannot see live search volumes — treat its estimates as guesses and decide yourself.",
        "Alt text and an XML sitemap help crawlers find and understand the store."],
    7: ["Each channel needs its own format: Instagram caption + image, Facebook post, newsletter subject + preheader.",
        "UTM tags (source, medium, campaign) plus a campaign coupon attribute each sale to a channel.",
        "A useful metric is actionable, comparable over time, attributable and tied to a decision."],
}
LAB_SHOTS = {1: ("harbour-home.png", "The Harbour & Co homepage after Lab 1 (docker test store) — the PP Task 1 screenshot."),
             2: ("harbour-products-admin.png", "Products > All Products after Lab 2: the AI-photographed T-shirt, imported products, the polo's price range, the category hierarchy — the PP Task 2 screenshot."),
             3: ("harbour-checkout.png", "Checkout after Lab 3: delivery options, PayNow / bank transfer and the privacy / terms notice — the PP Task 3 screenshot."),
             4: ("harbour-order-refund.png", "The order screen after Lab 4: coupon, restocked refund and the note to the customer — the PP Task 4 screenshot."),
             5: ("harbour-analytics-coupons.png", "Analytics > Coupons after Lab 5: the campaign coupon with its orders — the PP Task 5 screenshot.")}

# ------------------------------------------------------------------ content
h1("Introduction")
p(f"This Learner Guide accompanies the WSQ course {C.TITLE} ({C.COURSE_CODE}), conducted by {C.ORG}. It is a one-day "
  f"(8-hour) course mapped to the Skills Framework TSC {C.TSC_TITLE} ({C.TSC_CODE}, Level 4).")
p("You will build one online store from an empty WordPress site, with Generative AI as your co-worker: set the store up "
  "(Labs 1–4), then get it found in search and market its launch (Lab 5) — one lab per topic. AI drafts the homepage, product photos and copy, "
  "the catalogue CSV, the policies, the SEO and the campaign; you check every fact and approve anything public.")
p("This guide holds the full step-by-step instructions and every prompt. Each lab also has its own folder (labs/lab-NN-…/) "
  "with an instructions PDF, COPY-PROMPTS.txt, data, product assets and templates. Keep this guide for the assessment — it is open book.")

h1("Course Learning Outcomes")
p(f"Terminal Learning Outcome: {C.TLO}")
p("Enabling Learning Outcomes — on completion of this course, you will be able to:"); bullets(C.LEARNING_OUTCOMES)

h1("Course Topics")
p("The course has five topics, one for each learning unit of the approved Course Proposal. Each topic is split into numbered "
  "sub-topics; the labs run straight after the sub-topic they practise.")
table(["Topic", "Sub-topics", "Labs"],
      [(f"Topic {t['num']} — {t['title']} ({t['lu']} · {t['elo']})", "; ".join(f"{s['n']} {s['title']}" for s in t["subtopics"]),
        ", ".join(f"Lab {n}" for s in t["subtopics"] for n in s["labs"])) for t in C.TOPICS])

h1("How This Course Is Assessed")
bullets([C.ASSESSMENT["practical"], C.ASSESSMENT["oral"],
         "Open book: you may refer to the course slides, this Learner Guide and approved materials.", C.ASSESSMENT["note"],
         "An appeal process is available if you disagree with the assessment outcome."])
p("The Practical Performance has five tasks, one per topic. Each is ONE screenshot of the result of that topic's lab — keep your demo site as it is after Lab 5:")
table(["PP task", "From", "Your screenshot shows"], [(f"Task {t['n']} — {t['title']}", f"Lab {t['lab']}", t["shot"]) for t in PP_TASKS])

h1("Skills Framework Mapping")
h3("Abilities — assessed by the Practical Performance"); bullets([f"{c} — {t}" for c, t in C.ABILITIES])
h3("Knowledge — assessed by Oral Questioning"); bullets([f"{c} — {t}" for c, t in C.KNOWLEDGE])

h1("Before You Start — Setting Up for the Hands-On Labs")
h3("Log in to your demo training site")
p(f"The trainer assigns each learner one demo WordPress site. Open its /wp-admin page and sign in. The sites are reset before "
  f"every class, so experiment freely — never use them for a real shop.")
table(["Site", "Login page", "Username", "Password"], [(a, b, c, C.LAB_PASS) for a, b, c in C.LAB_LOGINS])
h3("What else you need")
bullets([f"A ChatGPT account ({C.AI_TOOL_URL}). The free tier works; image generation may be slower.",
         "A laptop with a modern browser, plus a private/incognito window to view the store as a customer.",
         "The labs/ folder from the LMS or the course repository — one folder per lab.",
         f"The demo hosting meets WooCommerce's requirements (PHP 7.2+, MySQL 5.6+ / MariaDB 10.0+, 128 MB memory, HTTPS). "
         f"The labs were tested on WordPress {C.STACK['wordpress']}, WooCommerce {C.STACK['woocommerce']} and Storefront {C.STACK['storefront']}."])
h3("WordPress plugins and themes used in the labs")
table(["Plugin / theme", "Lab", "Where to get it"],
      [("WooCommerce", "1", "Plugins > Add Plugin > 'WooCommerce' by Automattic"), ("Storefront theme", "1", "Appearance > Themes > Add New Theme"),
       ("Harbour & Co Toolkit", "1", "Plugins > Add Plugin > Upload Plugin > labs/lab-01-…/plugin/harbour-co-toolkit.zip"),
       ("All in One SEO", "6", "Plugins > Add Plugin > 'All in One SEO'"), ("MailPoet", "7", "Plugins > Add Plugin > 'MailPoet'")])
h3("The store you will build — Harbour & Co")
p(C.SCENARIO)
for n, t, s, d in C.PHASES: bullets([f"Phase {n} · {t} ({s}) — {d}"])
h3("The brand brief — attach it to every ChatGPT chat")
code(M.BRAND_BRIEF)
h3("Conventions used in every lab")
bullets(["Menu paths are written as they appear in the WordPress sidebar, e.g. WooCommerce > Settings > General.",
         "Shaded boxes hold the exact values to enter. Dark boxes are prompts — paste them into ChatGPT.",
         "Click Save changes after every settings screen; WooCommerce never saves automatically.",
         "AI drafts, you approve: check every fact against the brief or spec before it goes on the store."])
note("Every AI answer is a draft. Policies, prices and claims on a real store are your responsibility — the owner signs them off.")

DISC = {d["after"]: d for d in C.DISCUSSIONS}
LAB = {L["num"]: L for L in LABS}
def lab_section(L):
    h2(f"Key Concepts for Lab {L['num']}"); bullets(LAB_CONCEPTS[L["num"]])
    h2(f"Lab {L['num']} — {L['title']}")
    p(f"Phase {L['phase']} · {L['minutes']} minutes · {L['lo']} · folder labs/{L['slug']}/")
    p(L["hook"]); p(f"Objective: {L['objective']}"); h3("The business scenario"); p(L["scenario"])
    h3("You will deliver"); bullets(L["deliverables"])
    h3("Who does what"); bullets([f"AI does — {L['ai']}", f"You decide — {L['human']}"])
    h3("Plugins and themes"); bullets([f"{a} — {b}" for a, b in L["plugins"]])
    h3("Lab files"); table(["File", "What it is"], L["kit"])
    h3("Step by step")
    for i, st in enumerate(L["steps"], 1):
        if L["split"] and i in (1, L["split"] + 1):
            h3(f"Part {'A' if i == 1 else 'B'} — {L['part_titles'][0 if i == 1 else 1]}")
        p(f"{i}. {st['title']} — {st.get('where', '')}")
        if st.get("body"): p(st["body"])
        if st.get("value"): code(st["value"])
        if st.get("prompt"): promptb(st["prompt"])
        if st.get("expect"): p(f"✓ Expected: {st['expect']}")
    h3("Prompt Playbook — step → prompt → step → prompt")
    bullets([f"Step {i} · {'AI PROMPT' if st.get('prompt') else 'YOU'} · {st['title']}" for i, st in enumerate(L["steps"], 1)])
    f, cap = LAB_SHOTS[L["num"]]; image(os.path.join(SHOT, f), cap)
    h3("Checkpoint"); p(L["check"]); bullets([f"☐ {v}" for v in L["verify"]])
    h3("Troubleshooting"); table(["Symptom", "Fix"], L["trouble"])
    h3("Stretch challenge"); p(L["challenge"])
    pp = [x for x in PP_TASKS if x["lab"] == L["num"]]
    note(" ".join(f"PP Task {x['n']}: {x['shot']}" for x in pp))

for t in C.TOPICS:
    h1(f"Topic {t['code']} — {t['title']}  ({t['lu']} · {t['elo']} · {t['codes']})")
    p(t["pitch"])
    for st in t["subtopics"]:
        h2(f"{st['n']} {st['title']}")
        p(f"With AI: {st['ai']}." if st["cp"] else f"Added to this course: {st['ai']}.")
        bullets([f"{n} — {d}" for n, d in st["concepts"]])
        for n in st["labs"]: lab_section(LAB[n])
        d = DISC.get(st["n"])
        if d:
            h2(f"Activity — {d['title']}  ({d['mins']} minutes)"); p(d["brief"]); h3("Discussion prompts"); bullets(d["prompts"])
            h3("What to produce"); p(d["output"])
            note(f"Write your answer down. The same reasoning is what the Oral Questioning asks you to show for {d['knowledge']}.")

h1("Putting It Together — One Store, End to End")
bullets([f"Lab {L['num']} — {L['title']}: {L['check']}" for L in LABS])
note("If you can repeat these five checkpoints on your own store, you are ready for the Practical Performance and the Oral Questioning.")

h1("Rebuild the Store at Home")
p("The course repository has a docker/ folder that builds the finished Harbour & Co store on your own computer with the same plugins and data:")
code("cd docker\ndocker compose up -d\nbash setup.sh\nopen http://localhost:8088   (admin: /wp-admin)")

GLOSSARY = [
 ("Attribute","A characteristic of a product such as Size or Colour. Global attributes power layered navigation and are required to create variations."),
 ("Backorder","Allowing a product to be ordered when its stock has reached zero, to be fulfilled later."),
 ("Catalog visibility","Where a product appears — shop and search, shop only, search only, or hidden."),
 ("Category","A hierarchical grouping of products. Every product must belong to at least one; unassigned products fall into 'Uncategorized'."),
 ("Checkout","The page where the customer supplies their details, chooses shipping and payment, and places the order."),
 ("CMS (Content Management System)","Software for creating, editing, curating and publishing web content — here, WordPress with WooCommerce."),
 ("Coupon","A code that applies a percentage, fixed cart or fixed product discount, optionally with limits, restrictions and an expiry date."),
 ("Cross-sell","A complementary product promoted on the cart page, based on what the customer is already buying."),
 ("CSV importer / exporter","The built-in tool for creating or updating many products at once from a comma-separated file."),
 ("Downloadable product","A product delivered as a file after purchase, with an optional download limit and expiry."),
 ("Gateway","A payment service such as Stripe, PayPal or Square that processes the customer's payment."),
 ("Grouped product","A collection of related simple products that are purchased individually."),
 ("Order status","The stage an order has reached — pending payment, processing, completed, on hold, cancelled, refunded or failed."),
 ("Permalink / slug","The URL-friendly version of a name, used in the address of a product, category or tag."),
 ("Product Data panel","The metabox on the product edit screen holding the General, Inventory, Shipping, Linked Products and Attributes tabs."),
 ("Related products","Products shown automatically because they share categories or tags with the current product."),
 ("Restock","Returning refunded items to inventory so the stock figure stays accurate."),
 ("Shipping class","A grouping of products that share a shipping cost — for example bulky or fragile items."),
 ("Shipping zone","A geographic region with its own shipping methods and rates."),
 ("Shortcode","A bracketed tag such as [woocommerce_cart] that renders WooCommerce content inside a post or page."),
 ("Simple product","A standard shipped product with no options — the majority of a typical catalogue."),
 ("SKU","Stock Keeping Unit — the unique internal code identifying a product or variation."),
 ("Storefront","The official WooCommerce theme, built to work with every core feature."),
 ("Tag","A flat, non-hierarchical label used to relate products across categories."),
 ("Taxonomy","A way of grouping content. WooCommerce adds product categories, tags and attributes to WordPress."),
 ("Up-sell","A higher-value or better-quality product recommended on the product page instead of the current item."),
 ("Variable product","A product with variations, each of which may carry its own SKU, price, stock level and image."),
 ("Variation","One purchasable combination of a variable product's attributes, for example Size = Medium, Colour = Black."),
 ("Virtual product","A product that requires no shipping, such as a service."),
 ("Widget","A block of content placed in a theme's widget area — product lists, filters, categories, cart or search."),
 ("WooCommerce Blocks","Gutenberg blocks that display products by category, tag, attribute, rating or sales inside any post or page."),
 ("AEO (Answer Engine Optimization)","Structuring content so search engines can lift a direct answer into a featured snippet."),
 ("AI Overview","Google's AI-written summary at the top of results, citing a handful of sources."),
 ("Alt text","The text alternative for an image, read by screen readers and used by image search."),
 ("Block pattern","A reusable, pre-designed group of WordPress blocks — the toolkit adds five for Harbour & Co."),
 ("E-E-A-T","Experience, Expertise, Authoritativeness and Trustworthiness — Google's quality framework."),
 ("GEO (Generative Engine Optimization)","Earning citations and mentions inside AI-generated answers."),
 ("GST","Singapore's Goods and Services Tax — 9% since 1 January 2024."),
 ("Meta description","The ~155-character summary search engines may show under the page title."),
 ("Meta title","The page's clickable headline in search results — about 60 characters."),
 ("Order attribution","WooCommerce's record of where an order came from (UTM source, medium, campaign)."),
 ("PDPA","Singapore's Personal Data Protection Act 2012 — the basis of the store's privacy policy."),
 ("Prompt","The instruction you give an AI model: role, context, task, constraints and output format."),
 ("UTM tags","utm_source, utm_medium and utm_campaign added to a link so analytics can attribute a visit or sale."),
 ("WordPress AI Connectors","Settings > Connectors (WordPress 7.0+): one place to store AI provider keys for plugins."),
]
h1("Glossary")
B.append(("dl", sorted(GLOSSARY, key=lambda x: x[0].lower())))

# ------------------------------------------------------------------ Markdown mirror
def _anchor(t): return "".join(ch.lower() if ch.isalnum() else ("-" if ch in " -" else "") for ch in t)
def render_md():
    o = [f"# {C.TITLE} — Learner Guide", "",
         f"**WSQ Course Code:** {C.COURSE_CODE}  |  **Conducted by:** {C.ORG} ({C.UEN.replace('UEN: ', 'UEN ')})  |  **Version {C.VERSION} · {C.VERSION_DATE}**", "",
         "## Contents", ""]
    for k, *r in B:
        if k == "h1": o.append(f"- [{r[0]}](#{_anchor(r[0])})")
        elif k == "h2": o.append(f"  - [{r[0]}](#{_anchor(r[0])})")
    o.append("")
    for k, *r in B:
        if k == "h1": o += ["", f"## {r[0]}", ""]
        elif k == "h2": o += ["", f"### {r[0]}", ""]
        elif k == "h3": o += [f"**{r[0]}**", ""]
        elif k == "p": o += [r[0], ""]
        elif k == "bullets": o += [f"- {x}" for x in r[0]] + [""]
        elif k in ("code", "prompt"): o += ["```text", r[0], "```", ""]
        elif k == "note": o += [f"> **Note:** {r[0]}", ""]
        elif k == "image": o += [f"![{r[1]}]({os.path.relpath(r[0], REPO)})", "", f"*{r[1]}*", ""]
        elif k == "table":
            o += ["| " + " | ".join(r[0]) + " |", "|" + "---|" * len(r[0])]
            o += ["| " + " | ".join(str(c).replace("|", "/") for c in row) + " |" for row in r[1]] + [""]
        elif k == "dl": o += [f"- **{a}** — {b}" for a, b in r[0]] + [""]
    return "\n".join(o)
MD_OUT = os.path.join(REPO, f"LG-{C.SHORT_TITLE}.md")
open(MD_OUT, "w").write(render_md()); print("Saved", MD_OUT)

# ------------------------------------------------------------------ DOCX
BRAND = RGBColor(0xC2, 0x60, 0x3F); GREY = RGBColor(0x55, 0x5B, 0x66); INK = RGBColor(0x0B, 0x30, 0x60); CODEFG = RGBColor(0xF1, 0xED, 0xE4)
doc = Document(); doc.styles["Normal"].font.name = "Arial"; doc.styles["Normal"].font.size = Pt(11)
prodoc.style_headings(doc)
prodoc.add_cover_page(doc, "LEARNER GUIDE", C.TITLE, C.VERSION.lstrip("v"), org_logo=os.path.join(ASSETS, "tertiary-infotech-logo.png"),
                      course_logo=None, course_code=C.COURSE_CODE)
prodoc.add_version_control(doc, VH.ROWS)
prodoc.add_toc(doc)
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
def _shade_para(para, hexc):
    pPr = para._p.get_or_add_pPr(); shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexc); pPr.append(shd)
def _wrap(text, width=68):
    import textwrap, re
    out = []
    for line in text.split("\n"):
        m = re.match(r"\s*\S.*?\s{2,}(?=\S)", line)          # "Label      value" -> hang under the value column
        hang = " " * (m.end() if m else len(line) - len(line.lstrip()) + 2)
        out += textwrap.wrap(line, width, subsequent_indent=hang, break_long_words=False, break_on_hyphens=False) or [line]
    return out
def mono(text, dark=False):
    for line in _wrap(text):
        para = doc.add_paragraph(); para.paragraph_format.space_after = Pt(0)
        _shade_para(para, "2B2924" if dark else "F3F1EB")
        r = para.add_run(line if line else " "); r.font.name = "Consolas"; r.font.size = Pt(9); r.font.color.rgb = CODEFG if dark else INK
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
for k, *r in B:
    if k == "h1": doc.add_heading(r[0], level=1)
    elif k == "h2": doc.add_heading(r[0], level=2)
    elif k == "h3":
        para = doc.add_paragraph(); x = para.add_run(r[0]); x.bold = True; x.font.color.rgb = BRAND
    elif k == "p": doc.add_paragraph(r[0])
    elif k == "bullets":
        for x in r[0]: doc.add_paragraph(x, style="List Bullet")
    elif k == "code": mono(r[0])
    elif k == "prompt":
        para = doc.add_paragraph(); x = para.add_run("PROMPT — paste into ChatGPT"); x.bold = True; x.font.size = Pt(9); x.font.color.rgb = BRAND
        mono(r[0], dark=True)
    elif k == "note":
        para = doc.add_paragraph(); x = para.add_run("Note: "); x.bold = True; x.font.color.rgb = BRAND; para.add_run(r[0]).font.size = Pt(10)
    elif k == "image":
        if not os.path.exists(r[0]): raise SystemExit(f"ERROR: LG image missing: {r[0]}")
        doc.add_picture(r[0], width=Inches(6.0)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        x = cap.add_run(r[1]); x.italic = True; x.font.size = Pt(9); x.font.color.rgb = GREY
    elif k == "table":
        t = doc.add_table(rows=0, cols=len(r[0])); t.style = "Table Grid"
        hc = t.add_row().cells
        for i, h in enumerate(r[0]):
            hc[i].text = ""; x = hc[i].paragraphs[0].add_run(h); x.bold = True; x.font.size = Pt(9.5); x.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            prodoc._shade_cell(hc[i], "21201C")
        for row in r[1]:
            cells = t.add_row().cells
            for i, v in enumerate(row): cells[i].text = ""; cells[i].paragraphs[0].add_run(str(v)).font.size = Pt(9)
        doc.add_paragraph()
    elif k == "dl":
        for term, defn in r[0]:
            para = doc.add_paragraph(style="List Bullet"); x = para.add_run(term + " — "); x.bold = True; para.add_run(defn)
prodoc.add_page_numbers(doc); prodoc.enable_update_fields(doc)
OUT = os.path.join(REPO, "courseware", f"LG-{C.SHORT_TITLE}.docx"); doc.save(OUT); print("Saved", OUT)
