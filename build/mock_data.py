"""
Harbour & Co — the synthetic company pack every lab uses (brand brief, catalogue, supplier notes,
reference AI outputs, policy drafts, campaign plan). All people, emails and figures are fictional.
Reference outputs show what a good AI answer looks like; learners generate their own in ChatGPT.
"""
import course_data as C

BRAND_BRIEF = f"""HARBOUR & CO — BRAND BRIEF (paste or attach this in every ChatGPT chat)
=====================================================================
Who we are   Harbour & Co is a Singapore fashion label founded in 2019 by Rachel Lim.
             We make breathable city wear for the tropics: clothes that survive a hot
             commute and a cold office on the same day.
Studio shop  {C.STORE_ADDRESS} · open Tue–Sun, 11am–7pm
Online store WooCommerce on WordPress (the store you build today)
Email        {C.STORE_EMAIL}

Customers    Singapore professionals aged 25–40. They walk between MRT, office and
             hawker centre in 32°C heat, then sit in 20°C air-conditioning. They buy
             fewer, better pieces and care how a fabric is made.

Collections  The Everyday Edit — cotton tees, polos and caps (all year)
             Resort Linen      — linen shirts, trousers, rattan bag (new season, Nov launch)
             Layers            — denim jacket and merino scarf for cold offices and travel
             Accessories       — tote, belt, cap, crossbody bag

Voice        Warm, crisp, confident. Short sentences. Concrete facts over adjectives
             (fabric weight, fibre, fit, care). No hype words: no "game-changer",
             "elevate", "must-have", "luxurious". British spelling. Prices in S$,
             inclusive of 9% GST.

Look         Harbour Navy #1B2A41 · Sea Glass #5FA8A0 · Sand #EFE6D8 · Coral #E4774F
             Typeface Lato. Photography: soft daylight, sand or linen backgrounds,
             garments flat-laid or on a relaxed model, no harsh studio flash.

Promises     Free delivery above S$100 · flat S$5 islandwide · free pickup at the studio
             14-day returns on unworn items with tags · PayNow, bank transfer, card
Must never   Claim "100% sustainable", "eco-friendly" or medical/cooling benefits we
             cannot prove · name competitors · invent reviews or awards.
"""

STORE_SETUP_SHEET = f"""HARBOUR & CO — STORE SETUP SHEET (Lab 1)
=========================================
WooCommerce setup wizard
  Which one of these best describes you?  I'm already selling → Yes, in person (studio shop)
  Store name                              {C.STORE_NAME}
  Industry                                Clothing and accessories
  Store location                          Singapore
  Free features step                      Skip this step (we add plugins ourselves)

WooCommerce > Settings > General
  Address line 1 / 2                      71 Ayer Rajah Crescent / #02-18
  City / Postcode                         Singapore / 139951
  Selling location(s)                     Sell to specific countries → Singapore
  Enable taxes                            ticked
  Currency                                Singapore dollar (S$)   Position: Left   Decimals: 2

WooCommerce > Settings > Tax
  Prices entered with tax                 Yes, I will enter prices inclusive of tax
  Standard rates → Insert row             Country SG · Rate 9.0000 · Name GST · Priority 1

Theme                                     Storefront (Appearance > Themes > Add New Theme)
Plugin                                    Harbour & Co Toolkit (this folder: plugin/harbour-co-toolkit.zip)
Roles                                     Rachel Lim = Administrator · Daniel Koh = Shop manager
"""

# (name, sku, type, regular, sale, category, tags, stock, weight, art, colour, alt_colour)
CATALOGUE = [
    dict(name="Classic Cotton T-Shirt", sku="TSHIRT-CLASSIC-001", regular="29.90", sale="24.90", cat="Apparel > Shirts",
         tags="cotton, unisex, casual", stock=50, weight="0.2", art="tee", colour="#F4F1EA", lab=2,
         fabric="100% combed cotton, 180 gsm, pre-shrunk", fit="Relaxed unisex fit; true to size", care="Machine wash cold, line dry",
         short="Soft 100% combed cotton tee in a relaxed unisex fit. Pre-shrunk and machine-washable — made for Singapore heat.",
         long=["Our best-selling basic, cut from 180 gsm combed cotton that stays soft wash after wash. The relaxed unisex fit sits easy at the shoulder and skims the body, so it works tucked into trousers or worn loose on the weekend.",
               "It is pre-shrunk, so the size you buy is the size you keep. Wear it under the Classic Denim Jacket for the office, or on its own from MRT to hawker centre."],
         keyword="cotton t-shirt singapore", meta_title="Classic Cotton T-Shirt Singapore | Harbour & Co",
         meta_desc="Soft 180 gsm combed cotton tee in a relaxed unisex fit. Pre-shrunk, machine-washable, made for Singapore heat. Free delivery above S$100.",
         alt="White Harbour & Co classic cotton t-shirt laid flat on a sand background"),
    dict(name="Premium Polo Shirt", sku="POLO-PREMIUM-001", type="variable", regular="39.90", sale="", cat="Apparel > Shirts",
         tags="polo, smart-casual", stock=25, weight="0.25", art="polo", colour="#1E2230", alt_colour="#F7F7F4", lab=3,
         fabric="Cotton piqué, 210 gsm", fit="Tailored fit; sizes S, M, L", care="Machine wash cold, do not tumble dry",
         short="Cotton piqué polo with a tailored fit — smart enough for client meetings, cool enough for the walk there.",
         long=["A two-button polo in breathable 210 gsm cotton piqué. The ribbed collar holds its shape under a blazer, and the tailored cut keeps the line clean at the waist.",
               "Choose Black or White in S, M or L. Large is cut longer in the body and priced at S$41.90."],
         keyword="polo shirt men singapore", meta_title="Premium Cotton Piqué Polo Shirt | Harbour & Co",
         meta_desc="Tailored cotton piqué polo in Black or White, sizes S–L. Smart enough for meetings, breathable for Singapore weather. From S$39.90.",
         alt="Black Harbour & Co premium polo shirt with ribbed collar, flat lay"),
    dict(name="Cotton Cap", sku="CAP-COTTON-001", regular="19.90", sale="", cat="Accessories",
         tags="cotton, cap, everyday", stock=60, weight="0.1", art="cap", colour="#1B2A41", lab=2,
         fabric="Washed cotton twill", fit="Adjustable strap, one size", care="Hand wash, reshape while damp",
         short="Washed cotton twill cap with an adjustable strap. Shade for the queue, style for the photo.",
         long=["A six-panel cap in washed cotton twill with a pre-curved brim and an adjustable back strap.",
               "Harbour Navy goes with everything in the Everyday Edit."],
         keyword="cotton cap singapore", meta_title="Washed Cotton Cap in Harbour Navy | Harbour & Co",
         meta_desc="Six-panel washed cotton twill cap with a pre-curved brim and adjustable strap. One size, Harbour Navy. S$19.90 from Harbour & Co.",
         alt="Navy washed cotton cap with a curved brim on a sand background"),
    # -------- core range shipped in harbour-co-products.csv (Lab 2, Part B)
    dict(name="Linen Summer Shirt", sku="LINEN-SHIRT-001", regular="49.90", sale="", cat="Apparel > Shirts",
         tags="linen, summer, breathable", stock=40, weight="0.25", art="shirt", colour="#DCE7E5", lab=3, csv="core",
         fabric="100% linen", fit="Regular fit", care="Machine wash cold, iron while damp",
         short="Lightweight 100% linen shirt, cut for hot-weather comfort.",
         long=["Washed linen that softens every time you wear it. A regular fit with a soft collar and a curved hem you can leave untucked."],
         keyword="linen shirt singapore", meta_title="Linen Summer Shirt Singapore | Harbour & Co",
         meta_desc="Lightweight 100% linen shirt cut for hot-weather comfort. Washed for softness, regular fit, curved hem. S$49.90, free delivery over S$100.",
         alt="Pale sea-glass linen summer shirt with soft collar, flat lay"),
    dict(name="Classic Denim Jacket", sku="JACKET-DENIM-001", regular="89.90", sale="79.90", cat="Apparel > Outerwear",
         tags="denim, unisex", stock=25, weight="0.7", art="jacket", colour="#3D5A80", lab=3, csv="core",
         fabric="12 oz cotton denim", fit="Unisex regular fit", care="Wash inside out, cold",
         short="A timeless unisex denim jacket in mid-wash indigo.",
         long=["The layer for the 20°C office. Mid-wash 12 oz denim with two chest pockets and copper-tone buttons."],
         keyword="denim jacket singapore", meta_title="Classic Denim Jacket, Mid-Wash | Harbour & Co",
         meta_desc="Unisex mid-wash denim jacket in 12 oz cotton — the layer for cold offices and travel. Now S$79.90 (was S$89.90) at Harbour & Co.",
         alt="Mid-wash indigo denim jacket with two chest pockets, flat lay"),
    dict(name="Canvas Tote Bag", sku="TOTE-CANVAS-001", regular="24.90", sale="", cat="Accessories",
         tags="canvas, everyday", stock=60, weight="0.3", art="tote", colour="#E9DCC4", lab=3, csv="core",
         fabric="Heavy cotton canvas", fit="38 x 42 cm, 25 cm handles", care="Spot clean",
         short="Heavy-duty canvas tote for groceries, gym and laptops.",
         long=["Heavy cotton canvas with reinforced handles and an inside pocket. Fits a 14-inch laptop."],
         keyword="canvas tote bag singapore", meta_title="Heavy Canvas Tote Bag | Harbour & Co Singapore",
         meta_desc="Heavy cotton canvas tote with reinforced handles and an inside pocket — fits a 14-inch laptop. S$24.90 from Harbour & Co, Singapore.",
         alt="Natural canvas tote bag with two handles on a sand background"),
    dict(name="Merino Wool Scarf", sku="SCARF-MERINO-001", regular="34.90", sale="", cat="Accessories",
         tags="merino, winter, travel", stock=35, weight="0.15", art="scarf", colour="#8B9DA8", lab=3, csv="core",
         fabric="100% merino wool", fit="180 x 30 cm", care="Hand wash cold, dry flat",
         short="Ultra-soft merino scarf for travel and air-conditioned offices.",
         long=["Fine merino that keeps the office chill off without the itch. Folds small for the cabin bag."],
         keyword="merino scarf singapore", meta_title="Merino Wool Scarf for Office and Travel | Harbour & Co",
         meta_desc="Ultra-soft 100% merino scarf for air-conditioned offices and long flights. 180 x 30 cm, folds small. S$34.90 at Harbour & Co.",
         alt="Grey-blue merino wool scarf folded with fringed ends"),
    dict(name="Leather Belt", sku="BELT-LEATHER-001", regular="32.90", sale="", cat="Accessories",
         tags="leather, formal", stock=45, weight="0.2", art="belt", colour="#6B4A33", lab=3, csv="core",
         fabric="Full-grain leather, brushed-steel buckle", fit="Sizes 30–38 inch", care="Wipe clean, condition yearly",
         short="Full-grain leather belt with a brushed-steel buckle.",
         long=["A 3.5 cm full-grain leather belt that darkens with wear. Brushed-steel buckle, five holes."],
         keyword="leather belt singapore", meta_title="Full-Grain Leather Belt | Harbour & Co Singapore",
         meta_desc="3.5 cm full-grain leather belt with a brushed-steel buckle, sizes 30–38 inch. Ages well, wipes clean. S$32.90 from Harbour & Co.",
         alt="Brown full-grain leather belt with brushed-steel buckle, coiled"),
    # -------- new season: learners ask ChatGPT to turn SUPPLIER_NOTES into this CSV (Lab 2, Part B)
    dict(name="Resort Linen Camp Shirt", sku="RESORT-SHIRT-001", regular="59.90", sale="", cat="Apparel > Shirts",
         tags="linen, resort, breathable", stock=30, weight="0.25", art="resort", colour="#F2E8D8", alt_colour="#5FA8A0", lab=3, csv="new",
         fabric="100% European linen, 150 gsm", fit="Relaxed camp-collar fit", care="Machine wash cold, line dry",
         short="Camp-collar shirt in 150 gsm European linen with a sea-glass palm print. Cut loose for 32°C days.",
         long=["The hero of the Resort Linen Drop. A relaxed camp-collar shirt in 150 gsm European linen, printed with a sea-glass palm motif drawn in our studio.",
               "Boxy through the body and a touch shorter at the hem, so it looks right untucked over the Linen Wide-Leg Trousers."],
         keyword="linen camp shirt singapore", meta_title="Resort Linen Camp Shirt, Palm Print | Harbour & Co",
         meta_desc="Relaxed camp-collar shirt in 150 gsm European linen with a sea-glass palm print. Made for 32°C days. S$59.90 — part of the Resort Linen Drop.",
         alt="Sand linen camp-collar shirt with sea-glass palm print, flat lay"),
    dict(name="Linen Wide-Leg Trousers", sku="TROUSER-LINEN-001", regular="69.90", sale="", cat="Apparel > Bottoms",
         tags="linen, resort, relaxed", stock=30, weight="0.4", art="trousers", colour="#EFE6D8", lab=3, csv="new",
         fabric="Linen-cotton blend (55/45)", fit="High rise, wide leg, elastic back waist", care="Machine wash cold",
         short="High-rise wide-leg trousers in a linen-cotton blend. Air moves; creases stay polite.",
         long=["A 55/45 linen-cotton blend that keeps linen's breathability with fewer creases. High rise, wide leg, an elastic back waist and two deep pockets."],
         keyword="linen trousers singapore", meta_title="Linen Wide-Leg Trousers Singapore | Harbour & Co",
         meta_desc="High-rise wide-leg trousers in a breathable linen-cotton blend, with an elastic back and deep pockets. S$69.90 from Harbour & Co.",
         alt="Sand-coloured linen wide-leg trousers laid flat"),
    dict(name="Pleated Midi Skirt", sku="SKIRT-MIDI-001", regular="54.90", sale="46.90", cat="Apparel > Bottoms",
         tags="pleated, office, flowy", stock=25, weight="0.3", art="skirt", colour="#1B2A41", lab=3, csv="new",
         fabric="Recycled polyester crepe", fit="Midi length, elastic waist", care="Machine wash cold, hang dry",
         short="Knife-pleated midi skirt that moves when you walk and never needs ironing.",
         long=["Knife pleats in a fluid recycled-polyester crepe, set on a soft elastic waist. Midi length for the office, light enough for the walk home."],
         keyword="pleated midi skirt singapore", meta_title="Pleated Midi Skirt in Harbour Navy | Harbour & Co",
         meta_desc="Knife-pleated midi skirt in fluid crepe on an elastic waist. Office-ready and never needs ironing. Now S$46.90 (was S$54.90).",
         alt="Navy knife-pleated midi skirt laid flat on sand"),
    dict(name="Rattan Crossbody Bag", sku="BAG-RATTAN-001", regular="45.90", sale="", cat="Accessories",
         tags="rattan, resort, handmade", stock=20, weight="0.35", art="rattan", colour="#C9A46A", lab=3, csv="new",
         fabric="Hand-woven rattan, cotton lining, leather strap", fit="18 cm diameter", care="Wipe with a dry cloth",
         short="Hand-woven round rattan bag with a leather crossbody strap. Holds phone, card holder and keys.",
         long=["Hand-woven rattan on a round 18 cm frame, lined in cotton with a magnetic clasp. The adjustable leather strap wears crossbody or on the shoulder."],
         keyword="rattan bag singapore", meta_title="Round Rattan Crossbody Bag | Harbour & Co Singapore",
         meta_desc="Hand-woven 18 cm round rattan bag with cotton lining and an adjustable leather crossbody strap. S$45.90 — Resort Linen Drop.",
         alt="Round hand-woven rattan crossbody bag with leather strap"),
]
BY_SKU = {p["sku"]: p for p in CATALOGUE}
RESORT_SKUS = ["RESORT-SHIRT-001", "TROUSER-LINEN-001", "BAG-RATTAN-001", "LINEN-SHIRT-001"]
POLO_VARIATIONS = [("S", "Black", "POLO-S-BLK", "39.90"), ("M", "Black", "POLO-M-BLK", "39.90"), ("L", "Black", "POLO-L-BLK", "41.90"),
                   ("S", "White", "POLO-S-WHT", "39.90"), ("M", "White", "POLO-M-WHT", "39.90"), ("L", "White", "POLO-L-WHT", "41.90")]

SUPPLIER_NOTES = """SUPPLIER NOTES — Resort Linen Drop (from Rachel's WhatsApp, unedited)
=====================================================================
1) camp shirt, the palm one!! european linen 150gsm, relaxed/boxy, camp collar
   sku RESORT-SHIRT-001, sell 59.90, 30 pcs, weighs abt 250g. shirts category
2) wide leg pants linen/cotton 55/45, high waist, elastic back, deep pockets
   TROUSER-LINEN-001 — 69.90 — 30pcs — 400g — new category "Bottoms" under Apparel pls
3) pleated midi skirt navy, recycled poly crepe, no ironing!! 54.90 but launch promo 46.90
   SKIRT-MIDI-001, 25 pcs, 300g, bottoms too
4) rattan round bag w leather strap, handwoven, 18cm, cotton lining, magnet clasp
   BAG-RATTAN-001 45.90, only 20 pcs, 350g, accessories
all prices incl GST. tags: linen/resort stuff should be tagged "resort" so we can promo them
"""

KEYWORD_SEEDS = """KEYWORD SEEDS — Harbour & Co (Lab 5, Part A)
=====================================
Market          Singapore, English-language search
Pages to rank   Home page · Resort Linen Camp Shirt · Linen Wide-Leg Trousers · Classic Cotton T-Shirt
Seed terms      linen shirt singapore · linen pants women singapore · breathable office wear
                · camp collar shirt · cotton t-shirt singapore · resort wear singapore
Intent wanted   transactional (ready to buy) and commercial (comparing options)
Competitors     do NOT name or target competitor brand names
"""

CAMPAIGN_BRIEF = f"""CAMPAIGN BRIEF — {C.CAMPAIGN['name']} (Lab 5, Part B)
=========================================
Goal           Sell the four Resort Linen pieces in the first 14 days after launch.
Offer          {C.CAMPAIGN['coupon']} — 15% off the Resort Linen pieces · 14 days · one use per customer
Products       Resort Linen Camp Shirt · Linen Wide-Leg Trousers · Rattan Crossbody Bag · Linen Summer Shirt
Channels       Instagram (feed post + story) · Facebook page post · MailPoet newsletter to subscribers
Hashtag        {C.CAMPAIGN['hashtag']}
Tracking link  https://YOUR-SITE/product-category/apparel/?{C.CAMPAIGN['utm']}
               (newsletter: utm_source=newsletter&utm_medium=email&utm_campaign=resort-linen)
KPIs           orders using RESORT15 · revenue from the four products · newsletter click rate
Approval       Rachel approves every post and the newsletter before anything is published.
"""

PROMPT_RULES = "Use British spelling. Prices in S$ including 9% GST. Do not invent facts, reviews, awards or sustainability claims."
