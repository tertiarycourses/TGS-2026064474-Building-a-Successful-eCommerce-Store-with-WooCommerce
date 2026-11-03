"""
SINGLE SOURCE OF TRUTH — AI for eCommerce (TGS-2026064474), v16.0.

TSC: RET-CIE-4002-1.1 Content Management System Utilisation (Retail, Level 4).
Approved Course Proposal: CA-WSQ-2020-002216-v3 — 1 day, 8 h: Classroom 300 min (5 LUs x 60),
Practical 90 min (5 LUs x 18), Assessment 90 min (PP 75 + OQ 15).

v16.0 content comes from the trainer-merged master deck (build/source/AI for eCommerce - Merged.pptx):
seven topics — Generative AI for WordPress/WooCommerce, the five WooCommerce CMS topics, and SEO
in the age of AI search — and seven connected labs that run one storyline: Harbour & Co, a
Singapore fashion label, set up with GenAI (Labs 1-5) -> found in search (Lab 6) -> marketed (Lab 7).

Every artifact reads from this module + data_labs.py + mock_data.py:
  build_slides.py (deck, Claude Code course design via ccdeck.py), build_lesson_plan.py (LP),
  build_learner_guide.py (LG + Markdown mirror), build_labs.py (labs/ folders + PDFs + prompts page).
"""

# ------------------------------------------------------------------ metadata
TITLE        = "AI for eCommerce"
SHORT_TITLE  = "AI for eCommerce"
COURSE_CODE  = "TGS-2026064474"
VERSION      = "v16.0"
VERSION_DATE = "4 November 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 1
COURSE_URL   = "https://www.tertiarycourses.com.sg/casl-ai-for-ecommerce.html"
REPO_URL     = "https://github.com/tertiarycourses/TGS-2026064474-AI-for-eCommerce"

TSC_TITLE = "Content Management System Utilisation"
TSC_CODE  = "RET-CIE-4002-1.1"
TSC_SECTOR = "Retail"
TSC_DESC  = ("Manage the utilisation of content management systems to create, edit, curate and publish web "
             "content, monitor adherence to content management policies and guidelines, measure system "
             "performance, and recommend improvements to the organisation's web properties and assets.")

PLATFORM      = "WooCommerce"
PLATFORM_URL  = "https://woocommerce.com"
PLATFORM_REPO = "https://wordpress.org/plugins/woocommerce/"
AI_TOOL       = "ChatGPT"
AI_TOOL_URL   = "https://chatgpt.com"

# Versions verified in the docker sandbox (docker/) on 4 Nov 2026
STACK = dict(wordpress="7.1.4", woocommerce="11.2.1", storefront="4.6.2", aioseo="5.0.4", mailpoet="5.45.0")

# ------------------------------------------------------------------ demo training sites
# One site per learner, assigned by the trainer; wiped and re-imaged before every class.
LAB_LOGINS = [(f"wp{i}", f"https://wp{i}.tertiarytraining.com/wp-admin", f"training{i}@tertiaryinfotech.com")
              for i in range(1, 6)]
LAB_SITES       = [f"wp{i}.tertiarytraining.com" for i in range(1, 6)]
LAB_SITES_RANGE = "wp1.tertiarytraining.com – wp5.tertiarytraining.com"
LAB_LOGIN_PATH  = "/wp-admin"
LAB_PASS        = "Tertiary@888"
LAB_USER_RULE   = "trainingN@tertiaryinfotech.com, where N is your site number (wp3 → training3@tertiaryinfotech.com)"

# ------------------------------------------------------------------ the course store
STORE_NAME    = "Harbour & Co"
STORE_TAGLINE = "a Singapore fashion label making breathable city wear for the tropics"
STORE_ADDRESS = "71 Ayer Rajah Crescent, #02-18, Singapore 139951"
STORE_EMAIL   = "hello@harbourandco.example"
SCENARIO = ("Harbour & Co is a Singapore fashion label selling breathable city wear — linen shirts, polos, tees, "
            "skirts, trousers and accessories — from a studio shop at 71 Ayer Rajah Crescent. The founder, "
            "Rachel Lim, wants to sell online before the Resort Linen season launches. You are her eCommerce "
            "lead for the day: set the store up with Generative AI, get it found in search, then market the launch.")
PHASES = [
    (1, "Set up the store with GenAI", "Labs 1–5", "WooCommerce, an AI-designed homepage, AI product photos and copy, an AI-built catalogue, AI-drafted policies, and the orders that follow."),
    (2, "Get found — SEO with GenAI", "Lab 6", "Keyword research, meta titles, meta descriptions and alt text, written by AI and applied in All in One SEO."),
    (3, "Get customers — digital marketing with GenAI", "Lab 7", "Social posts, a MailPoet newsletter and a tracked campaign coupon — then the numbers that prove it worked."),
]
STORE_COUPON  = "WELCOME10 — 10% off, minimum spend S$50, one use per customer"
CAMPAIGN      = dict(name="Resort Linen Drop", coupon="RESORT15", hashtag="#HarbourResortLinen",
                     utm="utm_source=instagram&utm_medium=social&utm_campaign=resort-linen")
STORE_CUSTOMER = "Tan Wei Ling · tan.weiling@example.com · 8 Marina Boulevard, #12-04, Singapore 018981"

PREREQUISITE = "Basic WordPress operation is assumed in this course."

# ------------------------------------------------------------------ TSC
ABILITIES = [
    ("A1", "Monitor adherence to content management policies, guidelines and permissions on content management"),
    ("A2", "Develop and review metrics to measure performance of content management systems"),
    ("A3", "Recommend areas for improvements for a better customer experience in terms of organisation's web properties and assets"),
    ("A4", "Ensure smooth maintenance and consistent updates of content management systems"),
    ("A5", "Highlight and resolve issues related to content management systems"),
    ("A6", "Edit and curate web content"),
]
KNOWLEDGE = [
    ("K1", "Content management policies, guidelines and permissions on content management"),
    ("K2", "Web content for deployment"),
    ("K3", "Organisation's web properties and assets"),
    ("K4", "Creation and curation of web content guidelines"),
    ("K5", "Web content and platform management systems"),
    ("K6", "Types of performance metrics of content management systems"),
    ("K7", "Criteria for evaluating metrics to measure performance of content management systems"),
]
LEARNING_OUTCOMES = [
    "LO1: Setup and monitor WooCommerce CMS to ensure adherence to guidelines and policies. (A1, K1)",
    "LO2: Edit and curate product website on WooCommerce CMS. (A6, K2, K4)",
    "LO3: Maintain product web content on WooCommerce CMS. (A4, K2, K4)",
    "LO4: Recommend payment and shipping methods on WooCommerce CMS to improve customer experience. (A3, K3)",
    "LO5: Manage issues related to WooCommerce CMS such as sales, out-of-stock, promotion etc. (A5, K5)",
    "LO6: Manage WooCommerce CMS performance. (A2, K6, K7)",
]

# Course Proposal learning units — each 60 min classroom + 18 min practical.
LUS = [
    dict(lu="LU1", title="Overview of WooCommerce CMS", topics=[1, 2], labs=[1], elo="ELO1 (LO1)", codes=["A1", "K1"]),
    dict(lu="LU2", title="Manage Products on WooCommerce Store", topics=[3], labs=[2, 3], elo="ELO2a, ELO2b (LO2, LO3)", codes=["A4", "A6", "K2", "K4"]),
    dict(lu="LU3", title="Manage Payments and Shipping", topics=[4], labs=[4], elo="ELO3 (LO4)", codes=["A3", "K3"]),
    dict(lu="LU4", title="Manage Sales on WooCommerce Store", topics=[5], labs=[5], elo="ELO4 (LO5)", codes=["A5", "K5"]),
    dict(lu="LU5", title="Manage WooCommerce Performance", topics=[6, 7], labs=[6, 7], elo="ELO5 (LO6)", codes=["A2", "K6", "K7"]),
]

# ------------------------------------------------------------------ topics
TOPICS = [
    dict(num=1, code="01", lu="LU1", title="AI for WordPress and WooCommerce",
         subtitle="AI tools · Effective prompts · WordPress AI connectors · AI features in the editor",
         weighting="LU1 · LO1 · A1, K1 · AI toolkit used in every lab",
         concepts=[
            ("Choosing an AI tool", "ChatGPT, Gemini and Claude compared on strengths, ease of use and price."),
            ("Model tiers", "From fast and budget to heavy-duty models, for each provider."),
            ("Effective prompts", "Role, context, task, constraints, format and examples."),
            ("Prompting in practice", "Generate a replacement About Us page in line with E-E-A-T."),
            ("WordPress AI Connectors", "Connect Google, Anthropic or OpenAI from Settings > Connectors (WordPress 7.0+)."),
            ("AI in the editor", "Enable AI features, and know the WooCommerce Classic Editor limits."),
         ]),
    dict(num=2, code="02", lu="LU1", title="Overview of WooCommerce CMS",
         subtitle="What WooCommerce is · Installing it · Setup wizard · Themes · Widgets & shortcodes · Settings, currency & tax",
         weighting="LU1 · LO1 · A1, K1",
         concepts=[
            ("What WooCommerce is", "An open-source, fully customisable eCommerce platform built on WordPress, powering a large share of the world's online stores."),
            ("Six steps to a store", "Choose hosting, install WordPress, pick a theme, activate WooCommerce, run the setup wizard, then extend with plugins."),
            ("System requirements", "PHP 7.2+, MySQL 5.6+ or MariaDB 10.0+, a 128 MB WordPress memory limit, and HTTPS support."),
            ("Taxonomies and post types", "WooCommerce adds its own post types and taxonomies to WordPress to group and structure products."),
            ("Themes and widgets", "The theme sets the storefront's look; widgets surface products, filters and categories in widgetised areas."),
            ("Settings, currency and tax", "General, Products, Tax, Shipping, Payments and Privacy settings define how the store behaves and prices goods."),
         ]),
    dict(num=3, code="03", lu="LU2", title="Manage Products on WooCommerce Store",
         subtitle="Product types · AI product photos & copy · Variations · Categories, tags & attributes · Up-sells · CSV import",
         weighting="LU2 · LO2, LO3 · A4, A6, K2, K4",
         concepts=[
            ("Product types", "Simple, Grouped, Virtual, Downloadable, External/Affiliate and Variable each model a different kind of offer."),
            ("The Product Data panel", "General, Inventory, Shipping, Linked Products and Attributes — where the substance of a product is defined."),
            ("Images and galleries", "A featured image plus a gallery, with catalogue visibility controlling where the product appears."),
            ("Categories, tags, attributes", "Categories are hierarchical, tags are flat, and attributes drive filtering and product variations."),
            ("Up-sells and cross-sells", "Up-sells appear on the product page; cross-sells appear in the cart; related products are automatic."),
            ("CSV import and export", "Create or update hundreds of products in one pass, including variations, from a single CSV file."),
         ]),
    dict(num=4, code="04", lu="LU3", title="Manage Payments and Shipping",
         subtitle="Store policies · Online & offline payment methods · Gateways · Shipping zones · Flat rate, free shipping & local pickup",
         weighting="LU3 · LO4 · A3, K3",
         concepts=[
            ("Payment methods", "Online gateways such as Stripe and PayPal, plus offline options like bank transfer, cheque and cash on delivery."),
            ("Choosing a gateway", "Location, fees, supported currencies and whether the customer stays on your site all shape the decision."),
            ("Shipping zones", "A zone is a geographic region; each zone carries its own shipping methods and rates."),
            ("Flat rate shipping", "A standard cost per order, per item or per shipping class, defined inside a shipping zone."),
            ("Free shipping", "A powerful incentive — commonly gated behind a minimum order amount or a valid coupon."),
            ("Store policies", "Privacy (PDPA), returns, shipping and payment pages tell customers what to expect before they pay."),
         ]),
    dict(num=5, code="05", lu="LU4", title="Manage Sales on WooCommerce Store",
         subtitle="Orders & order statuses · Editing single orders · Refunds & restocking · Coupons and promotions",
         weighting="LU4 · LO5 · A5, K5",
         concepts=[
            ("Orders and statuses", "Pending, Processing, Completed, On-Hold, Cancelled, Refunded and Failed track an order's life."),
            ("Managing orders", "View, filter and edit orders; change status, edit line items, add fees and apply coupons."),
            ("Adding orders manually", "Phone and offline sales can be entered by hand and emailed to the customer for payment."),
            ("Refunds", "Refund manually or through the gateway, with the option to restock the returned items."),
            ("Stock issues", "Stock management, low-stock thresholds and out-of-stock handling prevent overselling."),
            ("Coupons and promotions", "Percentage, fixed cart and fixed product discounts, with usage limits and expiry dates."),
         ]),
    dict(num=6, code="06", lu="LU5", title="Manage WooCommerce Performance",
         subtitle="Reports & Analytics · Customer & stock reports · Dashboard widgets · eCommerce metrics · Google Analytics",
         weighting="LU5 · LO6 · A2, K6, K7",
         concepts=[
            ("WooCommerce Reports", "Orders, Customers, Stock and Taxes — the built-in view of how the store is performing."),
            ("Sales reports", "Gross and net sales by date, product and category, plus top sellers, top earners and coupon usage."),
            ("Customer and stock reports", "Customers versus guests, and low-stock, out-of-stock and on-backorder items."),
            ("Dashboard widgets", "At-a-glance store status on the WordPress dashboard, configurable through Screen Options."),
            ("eCommerce metrics", "Conversion rate, traffic, revenue by source, retention, repeat purchase and refund rate."),
            ("Google Analytics", "Integrating analytics attributes revenue to channels and shows where customers drop off."),
         ]),
    dict(num=7, code="07", lu="LU5", title="SEO in the Age of AI Search",
         subtitle="How search works · SEO, AEO & GEO · E-E-A-T · AI for SEO · On-page SEO · Digital marketing with GenAI",
         weighting="LU5 · LO6 · A2, K6, K7 (with A4, A6 for on-page content)",
         concepts=[
            ("How search works", "Crawl, index, rank and serve — and what a modern results page looks like."),
            ("SEO, AEO and GEO", "Rich snippets, featured snippets and AI Overviews, and how the three disciplines connect."),
            ("E-E-A-T", "Experience, Expertise, Authoritativeness and Trustworthiness."),
            ("AI tools for SEO", "Write prompts around objective, keywords, intent, structure and on-page needs."),
            ("Titles, descriptions and URLs", "The on-page elements that shape how a page appears in search."),
            ("Campaigns that measure themselves", "Social posts and newsletters carry a coupon and UTM tags, so Analytics shows which channel sold."),
         ]),
]

# ------------------------------------------------------------------ discussions (from the master deck)
DISCUSSIONS = [
    dict(topic=2, code="D1", knowledge="K1", mins=15,
         title="Discussion — Content Management Policies for Your Store",
         brief=("In pairs, consider a store you would run. Decide what content management policies, guidelines and "
                "user permissions it needs, and how you would monitor that people actually follow them."),
         prompts=["Who should be able to publish a product, and who should only be able to draft one?",
                  "Which WordPress/WooCommerce roles map to those responsibilities?",
                  "What product-content guidelines would you set — image size, description length, mandatory fields?",
                  "Who checks AI-written copy before it goes live, and against which brand rules?"],
         output="A short policy statement: the roles, the content guidelines, and how adherence is monitored."),
    dict(topic=4, code="D3", knowledge="K3", mins=15,
         title="Discussion — Recommend Payment and Shipping for Customer Experience",
         brief=("Working from the store you have built, recommend the payment and shipping mix that would give "
                "your customers the best experience — and justify the trade-offs."),
         prompts=["Which payment methods do your customers expect, and what does each one cost you?",
                  "Does the customer stay on your site, or get redirected? Why does that matter for conversion?",
                  "Would free shipping above a threshold raise your average order value or erode your margin?",
                  "Which shipping zones do you actually serve, and what happens to orders outside them?"],
         output="A recommended payment and shipping configuration with the customer-experience reason for each choice."),
    dict(topic=6, code="D5", knowledge="K6 and K7", mins=15,
         title="Discussion — Metrics to Measure Store Performance",
         brief=("Decide which metrics you would use to judge whether the store is succeeding, and what criteria "
                "make a metric worth tracking at all."),
         prompts=["Which three metrics would you put in front of the business owner every week?",
                  "What makes a metric useful — is it actionable, comparable, and tied to a decision?",
                  "What does a rising refund rate or a falling repeat-customer rate actually tell you?",
                  "Which report or tool produces each metric — WooCommerce Analytics or Google Analytics?"],
         output="A shortlist of performance metrics with the criteria used to select them and their data source."),
]

DAY_THEMES = {1: "Set up with GenAI → get found → get customers"}

# ------------------------------------------------------------------ schedule (minutes are the source; clock is computed)
# (minutes, kind, LU, text)  kind: admin / topic / lab / break / lunch / assess
_AM = [
    (15, "admin", "", "Welcome, trainer and learner introductions, ground rules, and mandatory digital attendance (AM)"),
    (15, "admin", "", f"Learning outcomes, course outline and Skills Framework (TSC {TSC_CODE}) briefing; lab environment, logins and the Harbour & Co scenario"),
    (25, "topic", "LU1", "Topic 1 — AI for WordPress and WooCommerce: choosing ChatGPT, Gemini or Claude; model tiers; the structure of an effective prompt; WordPress AI Connectors and AI features in the editor."),
    (34, "topic", "LU1", "Topic 2 — Overview of WooCommerce CMS: what WooCommerce is, installing it step by step, the setup wizard, themes, widgets, shortcodes, settings, currency and tax; facilitated discussion 'Content Management Policies for Your Store'."),
    (18, "lab", "LU1", "HANDS-ON — Lab 1: Launch Harbour & Co — WooCommerce Plus an AI-Designed Homepage"),
    (15, "break", "", "Tea break"),
    (25, "topic", "LU2", "Topic 3 — Manage Products: product types, the Product Data panel, descriptions, images and galleries, catalogue visibility; prompting ChatGPT for product photos and copy."),
    (9, "lab", "LU2", "HANDS-ON — Lab 2: Shoot and Write a Product with AI"),
    (15, "topic", "LU2", "Topic 3 — Variable products, categories, tags and attributes, up-sells and cross-sells, the CSV importer, the Customizer and WooCommerce Blocks; turning supplier notes into a CSV with AI."),
    (9, "lab", "LU2", "HANDS-ON — Lab 3: Let AI Build the New-Season Catalogue"),
]
_PM = [
    (10, "admin", "", "Mandatory digital attendance (PM)"),
    (33, "topic", "LU3", "Topic 4 — Manage Payments and Shipping: the store policies a customer reads before paying, online and offline payment methods, choosing a gateway, shipping zones, flat rate, free shipping and local pickup; facilitated discussion 'Recommend Payment and Shipping for Customer Experience'."),
    (18, "lab", "LU3", "HANDS-ON — Lab 4: AI Drafts the Policies, You Switch On Payments and Shipping"),
    (15, "break", "", "Tea break"),
    (30, "topic", "LU4", "Topic 5 — Manage Sales: orders and statuses, editing and adding orders, refunds and restocking, coupons and the three discount types; AI-drafted customer replies."),
    (18, "lab", "LU4", "HANDS-ON — Lab 5: Run a Day of Orders — Refund, Restock, Reply with AI"),
    (25, "topic", "LU5", "Topic 6 — Manage Performance: Reports and Analytics, customer and stock reports, dashboard widgets, eCommerce metrics and the criteria for evaluating them, Google Analytics; facilitated discussion 'Metrics to Measure Store Performance'."),
    (28, "topic", "LU5", "Topic 7 — SEO in the Age of AI Search: how search works, SEO / AEO / GEO, E-E-A-T, prompting AI for SEO, meta titles, descriptions, URLs, sitemaps and alt text; social posts, newsletters and UTM-tagged campaigns."),
    (9, "lab", "LU5", "HANDS-ON — Lab 6: Get Found — AI Writes the SEO, You Approve It"),
    (9, "lab", "LU5", "HANDS-ON — Lab 7: Launch the Resort Linen Drop — Social, Newsletter, Results"),
    (15, "admin", "", "Course summary and Q&A, TRAQOM survey, Assessment digital attendance, and Briefing for Assessment"),
    (75, "assess", "ASSESS", "Practical Performance (PP) — 75 minutes, open book, individually completed: eight screenshot tasks from the labs. Assesses abilities A1–A6."),
    (15, "assess", "ASSESS", "Oral Questioning (OQ) — 15 minutes, open book, conducted 1:1. Assesses knowledge K1–K7."),
]

def _clock(m):
    t = 9 * 60 + 30 + m; h, mm = divmod(t, 60)
    return f"{h if h <= 12 else h - 12}:{mm:02d}{'am' if h < 12 else 'pm'}"

def _expand(blocks, start):
    out = []; t = start
    for mins, kind, lu, text in blocks:
        out.append((_clock(t), _clock(t + mins), mins, kind, text, lu)); t += mins
    return out, t

_am, _t = _expand(_AM, 0)
assert _t == 180, _t                     # 9:30am – 12:30pm
_pm, _t2 = _expand(_PM, 240)             # lunch 12:30 – 1:30
assert _t2 == 540, _t2                   # 1:30pm – 6:30pm
SCHEDULE = {1: _am + [(_clock(180), _clock(240), 60, "lunch", "Lunch break", "")] + _pm}

def component_minutes():
    cr = sum(m for _, _, m, k, _, _ in SCHEDULE[1] if k in ("topic", "admin", "break"))
    pp = sum(m for _, _, m, k, _, _ in SCHEDULE[1] if k == "lab")
    asm = sum(m for _, _, m, k, _, _ in SCHEDULE[1] if k == "assess")
    return cr, pp, asm
_cr, _pp, _as = component_minutes()
assert (_cr, _pp, _as) == (300, 90, 90), (_cr, _pp, _as)
for _u in LUS:                           # CP: 18 min hands-on per LU
    assert sum(m for _, _, m, k, _, lu in SCHEDULE[1] if k == "lab" and lu == _u["lu"]) == 18, _u["lu"]

# ------------------------------------------------------------------ assessment (Course Proposal)
ASSESSMENT = dict(
    practical="Practical Performance (PP) — 75 minutes, open book, individual. Eight screenshot tasks drawn from Labs 1–7. Covers A1–A6.",
    oral="Oral Questioning (OQ) — 15 minutes, open book, conducted 1:1. Covers K1–K7.",
    note="A minimum of 75% attendance is required to be eligible for assessment and funding.",
)
PP_VERSION = "v16.1"

RECOMMENDED = [
    ("Search Engine Optimization (SEO)", "Enhance brand awareness and drive organic traffic to your new store."),
    ("Email Campaigns with Mailchimp", "Turn your customer list into repeat revenue with high-converting campaigns."),
    ("Professional Websites with WordPress", "Deepen the CMS skills underneath WooCommerce."),
    ("Agentic AI for Social Media Marketing", "Let AI agents plan, write and schedule your social calendar."),
]
