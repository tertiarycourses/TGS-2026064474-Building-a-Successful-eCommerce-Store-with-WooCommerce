"""
SINGLE SOURCE OF TRUTH — AI for eCommerce (TGS-2026064474), v16.2.

TSC: RET-CIE-4002-1.1 Content Management System Utilisation (Retail, Level 4).
Approved Course Proposal: CA-WSQ-2020-002216-v3 — 1 day, 8 h: Classroom 300 min (5 LUs x 60),
Practical 90 min (5 LUs x 18), Assessment 90 min (PP 75 + OQ 15).

v16.1 follows the Course Proposal structure: five topics, one per Learning Unit, each with its CP ELO and
the CP topic list as its sub-topics (plus the Generative-AI sub-topics this course adds). LU tables keep the CP LU titles
verbatim; v16.2 gives each topic an AI-forward title (Topic 1 Overview of AI for eCommerce Store, ...).
Teaching content comes from the trainer-merged master deck (build/source/AI for eCommerce - Merged.pptx).
Seven connected labs run one storyline: Harbour & Co, a Singapore fashion label, set up with GenAI
(Labs 1-5) -> found in search (Lab 6) -> marketed (Lab 7).

Every artifact reads from this module + data_labs.py + mock_data.py:
  build_slides.py (deck, Claude Code course design via ccdeck.py), build_lesson_plan.py (LP),
  build_learner_guide.py (LG + Markdown mirror), build_labs.py (labs/ folders + PDFs + prompts page).
"""

# ------------------------------------------------------------------ metadata
TITLE        = "AI for eCommerce"
SHORT_TITLE  = "AI for eCommerce"
COURSE_CODE  = "TGS-2026064474"
VERSION      = "v16.2"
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
# Course Proposal CA-WSQ-2020-002216-v3: one Terminal Learning Outcome, five Enabling Learning Outcomes
# (ELO2 in two parts), one per Learning Unit — labels and wording as approved.
TLO = "Learners will be able to manage WooCommerce content management system."
LEARNING_OUTCOMES = [
    "ELO1: Setup and monitor WooCommerce CMS to ensure adherence to guidelines and policies. (A1, K1)",
    "ELO2a: Edit and curate product website on WooCommerce CMS. (A6, K2)",
    "ELO2b: Maintain product web content on WooCommerce CMS. (A4, K4)",
    "ELO3: Recommend payment and shipping methods on WooCommerce CMS to improve customer experience. (A3, K3)",
    "ELO4: Manage issues related to WooCommerce CMS such as sales, out-of-stock, promotion etc. (A5, K5)",
    "ELO5: Manage WooCommerce CMS performance. (A2, K6, K7)",
]
LO_SHORT = ["Set up and monitor", "Edit and curate", "Maintain content", "Payments & shipping", "Manage issues", "Manage performance"]

# Course Proposal learning units — each 60 min classroom + 18 min practical. Topic N = LU N.
LUS = [
    dict(lu="LU1", title="Overview of WooCommerce CMS", topics=[1], labs=[1], elo="ELO1", codes=["A1", "K1"]),
    dict(lu="LU2", title="Manage Products on WooCommerce Store", topics=[2], labs=[2, 3], elo="ELO2a, ELO2b", codes=["A6", "K2", "A4", "K4"]),
    dict(lu="LU3", title="Manage Payments and Shipping", topics=[3], labs=[4], elo="ELO3", codes=["A3", "K3"]),
    dict(lu="LU4", title="Manage Sales on WooCommerce Store", topics=[4], labs=[5], elo="ELO4", codes=["A5", "K5"]),
    dict(lu="LU5", title="Manage WooCommerce Performance", topics=[5], labs=[6, 7], elo="ELO5", codes=["A2", "K6", "K7"]),
]

# ------------------------------------------------------------------ topics
# Five topics, one per LU. Topic titles are the CP learning-unit titles; the sub-topics are the CP topic list,
# in CP order (cp=True), plus the Generative-AI sub-topics this course adds (cp=False). `ai` is the AI angle
# each sub-topic brings to the Harbour & Co store; `labs` run straight after that sub-topic.
def _st(n, title, ai, concepts, cp=True, labs=()):
    return dict(n=n, title=title, ai=ai, concepts=concepts, cp=cp, labs=list(labs))

TOPICS = [
    dict(num=1, code="01", lu="LU1", elo="ELO1", codes="A1, K1", title="Overview of AI for eCommerce Store",
         short="Set up the store",
         pitch="Install WooCommerce, price in S$ with 9% GST, and let AI design the homepage.",
         subtopics=[
            _st("1.1", "Generative AI Tools for WooCommerce", "The AI co-worker for every lab", [
                ("Choosing an AI tool", "ChatGPT for content and images, Gemini for SEO and long files, Claude for long, careful writing."),
                ("Model tiers", "Each provider runs fast, budget models and heavy-duty ones; match the tier to the job."),
                ("Effective prompts", "Role, context, task, constraints and output format, with the brand brief attached."),
                ("WordPress AI Connectors", "Settings > Connectors (WordPress 7.0+) stores one Anthropic, Google or OpenAI key for every AI plugin."),
                ("AI in the editor", "Settings > AI turns on image generation, alt text and title suggestions; WooCommerce products still open in the classic editor.")], cp=False),
            _st("1.2", "Setup WooCommerce CMS", "Run the setup wizard with Harbour & Co's answers", [
                ("What WooCommerce is", "An open-source eCommerce plugin by Automattic that turns WordPress into a store."),
                ("Six steps to a store", "Hosting, WordPress, a theme, the WooCommerce plugin, the setup wizard, then extensions."),
                ("System requirements", "PHP 7.2+, MySQL 5.6+ or MariaDB 10.0+, a 128 MB WordPress memory limit and HTTPS."),
                ("Install and the wizard", "Plugins > Add Plugin > WooCommerce > Activate; the wizard asks store name, industry and location."),
                ("Taxonomies and post types", "WooCommerce adds products, orders and product categories, tags and attributes to WordPress.")]),
            _st("1.3", "Configure WooCommerce Themes", "An AI-written homepage in a Custom HTML block", [
                ("Themes", "Storefront is WooCommerce's own theme; third-party themes trade flexibility for support and speed."),
                ("Widgets and shortcodes", "Widgets surface products and filters in sidebars and footers; shortcodes such as [products] place store content in any page."),
                ("AI output to a page", "Paste AI HTML into a Custom HTML block, insert a block pattern, or paste Markdown that turns into blocks."),
                ("The toolkit plugin", "The Harbour & Co Toolkit adds brand styles and five block patterns: hero, collections, new arrivals, trust bar, policy links.")]),
            _st("1.4", "WooCommerce Settings and Options", "Set S$, 9% GST and the roles that keep AI drafts in check", [
                ("WooCommerce > Settings", "General, Products, Tax, Shipping, Payments, Accounts & Privacy, Emails and Advanced tabs."),
                ("Currency and location", "Singapore dollar; Default customer location = Shop country/region, so visitors see GST-inclusive prices."),
                ("Tax", "Prices entered inclusive of tax; one standard rate: SG, 9%, GST."),
                ("Roles as policy", "An Administrator changes settings; a Shop manager runs products, orders and coupons. That split is your content-management policy.")],
                labs=[1]),
         ]),
    dict(num=2, code="02", lu="LU2", elo="ELO2a, ELO2b", codes="A6, K2, A4, K4", title="Manage Products with AI",
         short="Build the catalogue",
         pitch="Shoot, write and import the new-season catalogue. AI drafts it; you check every fact.",
         subtopics=[
            _st("2.1", "Adding and Managing Products", "Spec sheet in, product page out", [
                ("Product types", "Simple, grouped, external/affiliate and variable, plus the virtual and downloadable options."),
                ("The Product Data panel", "General, Inventory, Shipping, Linked Products and Attributes: where a product's facts live."),
                ("Short and long descriptions", "The short description sits beside the price; the long one carries fabric, fit, size and care."),
                ("Catalogue visibility", "Shop and search results, shop only, search only, or hidden.")]),
            _st("2.2", "Adding Product Images and Galleries", "AI flat-lay photos and fact-checked AI copy", [
                ("Featured image and gallery", "One main image plus a gallery; square images keep the shop grid even."),
                ("Prompt the photo", "Square 1:1, flat lay from above, sand linen background, soft daylight, no text, logos or people."),
                ("Fact-check the copy", "Keep only what the spec sheet proves; delete 'cooling', 'eco-friendly' and other unprovable claims."),
                ("Alt text", "Colour, product and setting in plain words, for screen readers and image search.")],
                labs=[2]),
            _st("2.3", "Variable Product", "One polo, every size and colour", [
                ("Attributes used for variations", "Add Size and Colour, tick 'Used for variations', then generate the combinations."),
                ("Each variation is its own item", "Its own SKU, price, stock and image; a variation with no price cannot be bought.")]),
            _st("2.4", "Product Shipping Classes", "Group products that cost the same to ship", [
                ("Where classes live", "WooCommerce > Settings > Shipping > Classes; assign one in Product data > Shipping."),
                ("How they price", "A flat rate can add a cost per class, e.g. bulky or fragile items. Harbour & Co ships everything at one flat rate, so it needs none.")]),
            _st("2.5", "Managing Product Categories, Tags and Attributes", "A category tree AI can fill from a CSV", [
                ("Categories", "Hierarchical (Apparel > Shirts); every product needs one, or it lands in 'Uncategorized'."),
                ("Tags", "Flat labels that link products across categories, e.g. resort-linen."),
                ("Global attributes", "Products > Attributes: shared Size and Colour terms that power filters and variations.")]),
            _st("2.6", "Digital/Downloadable Product Handling", "Sell a size guide or lookbook as a file", [
                ("Virtual and downloadable", "Virtual needs no shipping; downloadable delivers a file with an optional limit and expiry."),
                ("Settings > Products > Downloadable products", "The file download method and the access rules for logged-in customers.")]),
            _st("2.7", "Set up Related Products, Up-Sells and Cross-Sells", "Raise the order value with linked products", [
                ("Up-sells", "Shown on the product page as a better or pricier choice: the tee up-sells the polo."),
                ("Cross-sells", "Shown in the cart as an add-on: the cap and the tote."),
                ("Related products", "Picked automatically from shared categories and tags.")]),
            _st("2.8", "Product CSV Importer and Exporter", "AI turns supplier notes into an import-ready CSV", [
                ("Import and export", "Products > Import / Export creates or updates hundreds of products, variations included."),
                ("Exact headers", "Type, SKU, Name, Regular price, Categories, Stock: the AI must use WooCommerce's column names."),
                ("First import", "Leave 'Update existing products' unticked; that option skips SKUs not yet in the store.")]),
            _st("2.9", "WooCommerce Customizer", "Tune the shop page without code", [
                ("Appearance > Customize > WooCommerce", "Store notice, product catalogue, product images and checkout options."),
                ("Product catalogue", "What the shop page shows first and how products are sorted, per row and per page.")]),
            _st("2.10", "WooCommerce Blocks", "Put products in any page", [
                ("Product blocks", "Show products by category, tag, attribute, rating or newest in any post or page."),
                ("Cart and Checkout blocks", "The block-based cart and checkout that new stores use by default.")],
                labs=[3]),
         ]),
    dict(num=3, code="03", lu="LU3", elo="ELO3", codes="A3, K3", title="Manage Payments and Shipping with AI",
         short="Open the checkout",
         pitch="Give customers the checkout they expect, and the policies that back it up.",
         subtopics=[
            _st("3.1", "Payment Methods", "Recommend the methods your customers expect", [
                ("Online gateways", "Stripe, PayPal and WooPayments take cards and wallets; check fees, currencies and payouts."),
                ("Choosing a gateway", "Location, fees, supported currencies and whether the customer stays on your site."),
                ("Offline methods", "Payments > Take offline payments: bank transfer (PayNow), cheque, cash on delivery. The order waits On hold until paid.")]),
            _st("3.2", "Shipping Options", "Flat rate, free above S$100, studio pickup", [
                ("Shipping zones", "A zone is a region with its own methods; Singapore is Harbour & Co's only zone."),
                ("Flat rate", "Costs are entered excluding tax: 4.59, taxable, charges S$5.00."),
                ("Free shipping", "Unlocked by a minimum order amount or a coupon."),
                ("Local pickup", "Collect from the studio at no charge.")]),
            _st("3.3", "Store Policies Drafted with AI", "Privacy, returns, shipping and payment pages in minutes", [
                ("Four pages customers read", "Privacy (PDPA 2012), Returns & Refunds, Shipping & Delivery, Payment Methods."),
                ("Facts in, policy out", "Give the AI the policy fact sheet; every number must match the checkout."),
                ("Not legal advice", "The owner reviews and signs off every policy before it is published.")],
                cp=False, labs=[4]),
         ]),
    dict(num=4, code="04", lu="LU4", elo="ELO4", codes="A5, K5", title="Manage Sales with AI",
         short="Run the day's orders",
         pitch="Take the order, fix the problem, keep the customer.",
         subtopics=[
            _st("4.1", "Manage Orders and Issues", "Read an order and fix it before it ships", [
                ("Order statuses", "Pending payment, On hold, Processing, Completed, Cancelled, Refunded, Failed."),
                ("Editing an order", "Change status, line items, fees, coupons and addresses; add notes."),
                ("Manual orders", "Phone and studio sales entered by hand, then emailed for payment."),
                ("Stock issues", "Stock management, low-stock thresholds and out-of-stock handling stop overselling.")]),
            _st("4.2", "Manage Refund", "Refund the tote and put it back in stock", [
                ("Manual or gateway refunds", "Refund through the gateway, or manually for bank transfers."),
                ("Restock", "Tick 'Restock refunded items' so the stock figure stays right.")]),
            _st("4.3", "Manage Coupon and Promotion", "WELCOME10 and RESORT15, built and checked", [
                ("Three discount types", "Percentage, fixed cart and fixed product discounts."),
                ("Limits", "Minimum spend, usage limits, product restrictions and expiry dates.")]),
            _st("4.4", "Customer Replies Drafted with AI", "The apology email, with the right refund figure", [
                ("Facts first", "Give the AI the order, the complaint and the decision you have already made."),
                ("Check the maths", "Tote S$24.90 less its share of WELCOME10 = S$22.41, the figure WooCommerce shows."),
                ("Send from the order", "Order notes > Note to customer emails the reply and keeps it on the record.")],
                cp=False, labs=[5]),
         ]),
    dict(num=5, code="05", lu="LU5", elo="ELO5", codes="A2, K6, K7", title="Manage Store Performance with AI",
         short="Prove what sells",
         pitch="Read the reports, get found in AI search, and run a campaign that tracks itself.",
         subtopics=[
            _st("5.1", "Sales Reports", "Pick the three numbers the owner sees every week", [
                ("Reports and Analytics", "Orders, revenue, products, categories, coupons, customers and stock."),
                ("eCommerce metrics", "Conversion rate, average order value, revenue by channel, repeat purchase and refund rate."),
                ("Criteria for a metric", "Actionable, comparable over time, attributable to a cause, and tied to a decision.")]),
            _st("5.2", "Dashboard Widgets", "Store status at a glance", [
                ("WooCommerce Status widget", "Sales this month, top seller, orders awaiting processing, low and out-of-stock items."),
                ("Screen Options", "Choose which widgets each admin user sees on the dashboard.")]),
            _st("5.3", "Google Analytics Integration", "See which channel brought the buyer", [
                ("Google Analytics for WooCommerce", "Sends product views, add-to-cart and purchase events to GA4."),
                ("Order attribution", "WooCommerce records each order's source, medium and campaign from its UTM tags."),
                ("Extending the store", "Subscriptions, Bookings and Memberships add their own reports.")]),
            _st("5.4", "Search Performance: SEO in the Age of AI Search", "AI writes the meta titles, descriptions and alt text", [
                ("How search works", "Crawl, index, rank and serve, and what a modern results page holds."),
                ("SEO, AEO and GEO", "Rank in results, win the featured answer, and get cited in AI Overviews."),
                ("E-E-A-T", "Experience, Expertise, Authoritativeness and Trustworthiness."),
                ("On-page SEO", "Meta title ≈ 60 characters (AIOSEO: 600 pixels), meta description ≈ 155, clean URLs, a sitemap and alt text.")],
                cp=False, labs=[6]),
            _st("5.5", "Campaign Performance: AI Marketing That Measures Itself", "Social posts and a newsletter with a coupon and UTM tags", [
                ("One campaign, three channels", "Instagram, Facebook and a MailPoet newsletter, each in its own format."),
                ("UTM tags plus a coupon", "utm_source, utm_medium and utm_campaign, plus RESORT15, attribute each sale to a channel."),
                ("Read the result", "Analytics > Coupons and the order's attribution show which channel sold.")],
                cp=False, labs=[7]),
         ]),
]
SUBTOPICS = {s["n"]: s for t in TOPICS for s in t["subtopics"]}


# ------------------------------------------------------------------ discussions (from the master deck)
DISCUSSIONS = [
    dict(topic=1, after="1.4", code="D1", knowledge="K1", mins=15,
         title="Discussion — Content Management Policies for Your Store",
         brief=("In pairs, consider a store you would run. Decide what content management policies, guidelines and "
                "user permissions it needs, and how you would monitor that people actually follow them."),
         prompts=["Who should be able to publish a product, and who should only be able to draft one?",
                  "Which WordPress/WooCommerce roles map to those responsibilities?",
                  "What product-content guidelines would you set — image size, description length, mandatory fields?",
                  "Who checks AI-written copy before it goes live, and against which brand rules?"],
         output="A short policy statement: the roles, the content guidelines, and how adherence is monitored."),
    dict(topic=3, after="3.3", code="D3", knowledge="K3", mins=15,
         title="Discussion — Recommend Payment and Shipping for Customer Experience",
         brief=("Working from the store you have built, recommend the payment and shipping mix that would give "
                "your customers the best experience — and justify the trade-offs."),
         prompts=["Which payment methods do your customers expect, and what does each one cost you?",
                  "Does the customer stay on your site, or get redirected? Why does that matter for conversion?",
                  "Would free shipping above a threshold raise your average order value or erode your margin?",
                  "Which shipping zones do you actually serve, and what happens to orders outside them?"],
         output="A recommended payment and shipping configuration with the customer-experience reason for each choice."),
    dict(topic=5, after="5.3", code="D5", knowledge="K6 and K7", mins=15,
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
    (25, "topic", "LU1", "Topic 1 · 1.1 — Generative AI Tools for WooCommerce: choosing ChatGPT, Gemini or Claude; model tiers; the structure of an effective prompt; WordPress AI Connectors and AI features in the editor."),
    (34, "topic", "LU1", "Topic 1 · 1.2–1.4 — Setup WooCommerce CMS (installing it, the setup wizard, taxonomies), Configure WooCommerce Themes (themes, widgets, shortcodes, AI-written pages) and WooCommerce Settings and Options (currency, 9% GST, roles); facilitated discussion 'Content Management Policies for Your Store'."),
    (18, "lab", "LU1", "HANDS-ON — Lab 1: Launch Harbour & Co — WooCommerce Plus an AI-Designed Homepage"),
    (15, "break", "", "Tea break"),
    (15, "topic", "LU2", "Topic 2 · 2.1–2.2 — Adding and Managing Products (product types, the Product Data panel, descriptions, grouped products, catalogue visibility) and Adding Product Images and Galleries (prompting ChatGPT for product photos and fact-checked copy)."),
    (9, "lab", "LU2", "HANDS-ON — Lab 2: Shoot and Write a Product with AI"),
    (25, "topic", "LU2", "Topic 2 · 2.3–2.10 — Variable Product, Product Shipping Classes, Categories, Tags and Attributes, Digital/Downloadable Products, Related Products, Up-Sells and Cross-Sells, the Product CSV Importer and Exporter (an AI-built catalogue), the WooCommerce Customizer and WooCommerce Blocks."),
    (9, "lab", "LU2", "HANDS-ON — Lab 3: Let AI Build the New-Season Catalogue"),
]
_PM = [
    (10, "admin", "", "Mandatory digital attendance (PM)"),
    (33, "topic", "LU3", "Topic 3 · 3.1–3.3 — Payment Methods (online gateways, choosing a gateway, offline methods), Shipping Options (zones, flat rate, free shipping, local pickup) and Store Policies Drafted with AI; facilitated discussion 'Recommend Payment and Shipping for Customer Experience'."),
    (18, "lab", "LU3", "HANDS-ON — Lab 4: AI Drafts the Policies, You Switch On Payments and Shipping"),
    (15, "break", "", "Tea break"),
    (30, "topic", "LU4", "Topic 4 · 4.1–4.4 — Manage Orders and Issues (statuses, editing and manual orders, stock issues), Manage Refund (refunds and restocking), Manage Coupon and Promotion (the three discount types) and Customer Replies Drafted with AI."),
    (18, "lab", "LU4", "HANDS-ON — Lab 5: Run a Day of Orders — Refund, Restock, Reply with AI"),
    (25, "topic", "LU5", "Topic 5 · 5.1–5.3 — Sales Reports (reports, eCommerce metrics and the criteria for evaluating them), Dashboard Widgets and Google Analytics Integration; facilitated discussion 'Metrics to Measure Store Performance'."),
    (20, "topic", "LU5", "Topic 5 · 5.4 — Search Performance: how search works, SEO / AEO / GEO, E-E-A-T, prompting AI for SEO, meta titles, descriptions, URLs, sitemaps and alt text."),
    (9, "lab", "LU5", "HANDS-ON — Lab 6: Get Found — AI Writes the SEO, You Approve It"),
    (8, "topic", "LU5", "Topic 5 · 5.5 — Campaign Performance: AI-written social posts and a newsletter carrying a coupon and UTM tags, so Analytics shows which channel sold."),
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

import re as _re
def slide_range(text, kind, MARK, labs):
    """Deck slides for one schedule row. Marks: s<sub-topic> (e.g. s2.3), lab<N>, d<topic>, wrap, assess, t1."""
    order = sorted(v for k, v in MARK.items() if k != "end")
    def nxt(v): return min([s for s in order if s > v] + [MARK["end"]])
    def rng(a, b):
        x, y = MARK[a], nxt(MARK[b]) - 1; return f"{x}–{y}" if y > x else f"{x}"
    if kind == "lab":
        n = int(text.split("Lab ")[1].split(":")[0]); return "Slides " + rng(f"lab{n}", f"lab{n}") + f", labs/{labs[n - 1]['slug']}/"
    if kind == "topic":
        m = _re.match(r"Topic (\d) · (\d+\.\d+)(?:–(\d+\.\d+))?", text)
        out = "Slides " + rng(f"s{m.group(2)}", f"s{m.group(3) or m.group(2)}")
        if "discussion" in text: out += ", " + rng(f"d{m.group(1)}", f"d{m.group(1)}")
        return out
    if kind == "assess": return "PP + OQ papers"
    if "Briefing" in text or "summary" in text: return "Slides " + rng("wrap", "wrap") + ", " + rng("assess", "assess")
    if text.startswith("Learning outcomes") or text.startswith("Welcome"): return f"Slides 1–{MARK['t1'] - 1}"
    return "QR"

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
