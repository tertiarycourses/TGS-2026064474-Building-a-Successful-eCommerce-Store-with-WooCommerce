"""
The five connected labs — one per topic — single source for the deck, Learner Guide, Lesson Plan,
labs/ folders, instruction PDFs, the Lab Prompts page and the PP (one task per lab, v16.3).

One store, one storyline: Harbour & Co, a Singapore fashion label.
  Phase 1  Set up the store with GenAI                     Labs 1–4
  Phase 2  Get found and get customers with GenAI          Lab 5
The labs are composed from seven source parts (_PARTS, the v16.2 labs). Lab 2 runs parts 2+3 and Lab 5 runs
parts 6+7 as Part A and Part B of one 18-minute lab.
Menu paths verified on WordPress 7.1.4 + WooCommerce 11.2.1 + Storefront 4.6.2 (docker/, 4 Nov 2026).

Step keys: title, body, where (menu path / tool), value (shaded box: exact values to enter),
prompt (paste into ChatGPT), expect (what you should see).
"""
import course_data as C
import mock_data as M

CHATGPT = "ChatGPT (chatgpt.com) — a new chat"
RULES = M.PROMPT_RULES

_PARTS = [
# ====================================================================== LAB 1
dict(num=1, slug="lab-01-launch-harbour-and-co", phase=1, topic=1, lu="LU1", minutes=18, icon="store",
     short="Launch the store",
     title="Launch Harbour & Co — WooCommerce Plus an AI-Designed Homepage",
     hook="Install WooCommerce, run the wizard, then let ChatGPT design the homepage you publish.",
     lo="ELO1 · A1, K1 (with A6)",
     objective="Set up and monitor a WooCommerce CMS so it follows the store's guidelines, policies and permissions (A1, K1).",
     scenario=("Rachel Lim has a WordPress site and a studio shop, but no online store. Today you install WooCommerce, "
               "set Singapore dollars and 9% GST the way her accountant wants, give her shop manager the right role, "
               "and publish a homepage that ChatGPT designs from the Harbour & Co brand brief."),
     deliverables=["WooCommerce installed and the setup wizard completed for Harbour & Co",
                   "Store address, S$ currency and 9% GST (prices inclusive) saved",
                   "Storefront theme and the Harbour & Co Toolkit plugin active",
                   "An AI-designed homepage published and set as the front page",
                   "A Shop manager user for Daniel Koh — the permissions policy in action"],
     ai="ChatGPT writes the homepage copy and the page layout as WordPress-ready HTML.",
     human="You choose the layout, check every claim against the brand brief, and decide who may publish.",
     plugins=[("WooCommerce", "Plugins > Add Plugin > search 'WooCommerce' (by Automattic)"),
              ("Storefront theme", "Appearance > Themes > Add New Theme > search 'Storefront'"),
              ("Harbour & Co Toolkit", "Plugins > Add Plugin > Upload Plugin > plugin/harbour-co-toolkit.zip")],
     kit=[("data/brand-brief.txt", "The Harbour & Co brand brief — attach it to every ChatGPT chat"),
          ("data/store-setup-sheet.txt", "Every value you enter in the wizard and Settings"),
          ("plugin/harbour-co-toolkit.zip", "WordPress plugin: brand styles, Harbour & Co block patterns, block editor for products"),
          ("plugin/harbour-co-toolkit/", "The plugin's source code (read it — it is one PHP file and one CSS file)"),
          ("templates/harbour-home.html", "Reference homepage (what a good AI answer looks like) — paste into a Custom HTML block"),
          ("templates/harbour-about.html", "Reference About Us page"),
          ("assets/images/harbour-co-logo-light.png", "Logo for the navy header (Appearance > Customize > Site Identity)"),
          ("assets/images/harbour-co-logo.png", "Logo for light backgrounds (emails, documents)"),
          ("assets/images/hero-resort-linen.jpg", "Homepage hero image")],
     flow=[("login", "Log in", "Your demo site /wp-admin with your training login.", "human"),
           ("download", "Install WooCommerce", "Plugins > Add Plugin, then run the setup wizard.", "human"),
           ("gear", "Set money rules", "S$, 9% GST inclusive, Singapore selling location.", "human"),
           ("wand", "AI designs the homepage", "ChatGPT turns the brand brief into page HTML.", "ai"),
           ("eyecheck", "You check and publish", "Fix any claim the brief does not support; publish.", "human"),
           ("users", "Set permissions", "Daniel Koh becomes Shop manager, not Administrator.", "human")],
     check="Your site's front page shows the Harbour & Co homepage, prices display in S$, and Users lists Daniel Koh as Shop manager.",
     steps=[
        dict(title="Log in to your demo site", where="Browser",
             body=("Open your assigned site's /wp-admin page and sign in. Your username is trainingN@tertiaryinfotech.com, "
                   "where N is your site number. The demo hosting already meets the WooCommerce requirements "
                   "(PHP 7.2+, MySQL 5.6+ or MariaDB 10.0+, 128 MB memory, HTTPS)."),
             value="https://wp1.tertiarytraining.com/wp-admin   →   training1@tertiaryinfotech.com   ·   Tertiary@888\n(use YOUR site number: wp2 → training2@…, wp3 → training3@…)"),
        dict(title="Install and activate WooCommerce", where="Plugins > Add Plugin",
             body="Search for WooCommerce. Check the author is Automattic, click Install Now, then Activate.",
             value="Plugins > Add Plugin > search: WooCommerce > Install Now > Activate",
             expect="The 'Welcome to Woo!' setup wizard opens."),
        dict(title="Run the setup wizard for Harbour & Co", where="WooCommerce setup wizard",
             body=("Click Set up my store. Answer 'Which one of these best describes you?' with I'm already selling, then "
                   "fill in 'Tell us a bit about your store'. On 'Get a boost with our free features' click Skip this step — "
                   "we add our own plugins."),
             value="Store name: Harbour & Co   ·   Industry: Clothing and accessories   ·   Location: Singapore",
             expect="You land on WooCommerce > Home with a setup task list."),
        dict(title="Set the address, selling location and currency", where="WooCommerce > Settings > General",
             body=("Enter the studio address, sell to Singapore only, set the default customer location to the shop base "
                   "(otherwise visitors whose location is unknown see prices without GST), tick Enable taxes, and set the "
                   "currency options. Save changes."),
             value="71 Ayer Rajah Crescent · #02-18 · Singapore · 139951\nSelling location(s): Sell to specific countries → Singapore\nDefault customer location: Shop country/region · Enable taxes ✓\nCurrency: Singapore dollar ($) — SGD · Position: Left · Thousand separator , · Decimal separator . · Decimals: 2",
             expect="A Tax tab appears beside General."),
        dict(title="Enter prices inclusive of 9% GST", where="WooCommerce > Settings > Tax",
             body=("Choose 'Yes, I will enter prices inclusive of tax' and save. Open Standard rates, click Insert row and add "
                   "the Singapore GST rate. Every price you type from now on already contains GST."),
             value="Country code: SG · Rate %: 9.0000 · Tax name: GST · Priority: 1 · Shipping: ticked"),
        dict(title="Apply the Storefront theme", where="Appearance > Themes > Add New Theme",
             body="Search for Storefront, Install, then Activate. Storefront is the official WooCommerce theme."),
        dict(title="Upload the Harbour & Co Toolkit plugin", where="Plugins > Add Plugin > Upload Plugin",
             body=("Choose plugin/harbour-co-toolkit.zip from this lab folder, click Install Now, then Activate Plugin. "
                   "It adds the brand colours and Lato font, a 'Harbour & Co' block-pattern category, shows SGD prices as "
                   "S$ (WooCommerce's default symbol is a plain $), and offers an optional block editor for products "
                   "(Settings > Harbour & Co) so the WordPress AI tools work on product pages."),
             expect="Plugins lists 'Harbour & Co Toolkit' as active; prices now read S$."),
        dict(title="Ask ChatGPT to design the homepage", where=CHATGPT,
             body="Attach data/brand-brief.txt (paperclip icon) and paste the prompt. Read the answer before you use it.",
             prompt=("ROLE: You are a senior eCommerce web designer who builds WooCommerce storefronts.\n"
                     "CONTEXT: The attached brand brief describes Harbour & Co, a Singapore fashion label. The site runs "
                     "WordPress with the Storefront theme. The page will go inside ONE WordPress 'Custom HTML' block.\n"
                     "TASK: Write the homepage as a single self-contained HTML snippet with these sections in order:\n"
                     "1. Hero — headline, one-line pitch, two buttons: 'Shop Resort Linen' (/product-category/apparel/) and 'Our story' (/about-us/)\n"
                     "2. Three collection cards — The Everyday Edit, Resort Linen, Layers — one sentence each\n"
                     "3. A trust bar — free delivery above S$100, 14-day returns, PayNow and card, studio pickup\n"
                     "4. A short founder note from Rachel Lim (3 sentences)\n"
                     "CONSTRAINTS: Use only inline CSS in a <style> block scoped to a .hc-home wrapper. Colours #1B2A41, "
                     "#5FA8A0, #EFE6D8, #E4774F; font Lato. No JavaScript, no external images, no <html>/<head>/<body> tags. "
                     "Mobile-friendly (stack cards under 700px). " + RULES + "\n"
                     "FORMAT: One HTML code block, then a 3-bullet list of any claim I should double-check."),
             expect="One HTML code block plus a short list of claims to verify. Compare yours with templates/harbour-home.html."),
        dict(title="Publish the homepage", where="Pages > Add Page",
             body=("Title the page Home. Click + (block inserter), add a Custom HTML block and paste the HTML. "
                   "Then click + again > Patterns > Harbour & Co and insert 'New arrivals grid' below it — it lists your "
                   "newest products automatically. In the Page sidebar set Template: Full width. Publish."),
             value="Block: Custom HTML (paste AI answer)  +  Pattern: Harbour & Co > New arrivals grid  ·  Template: Full width"),
        dict(title="Make it the front page", where="Settings > Reading",
             body="Under 'Your homepage displays' choose A static page and pick Home. Save changes, then view the site.",
             value="Your homepage displays: A static page · Homepage: Home · Posts page: — Select —"),
        dict(title="Add the logo and the main menu", where="Appearance > Customize > Site Identity · Appearance > Menus",
             body=("Upload assets/images/harbour-co-logo-light.png as the Logo (the header is navy) and Publish. Then create a "
                   "menu called Main menu with Home, Shop and About Us, tick Display location: Primary Menu, and Save Menu — "
                   "otherwise Storefront lists every page, including Cart and Sample Page."),
             value="Main menu → Home · Shop · About Us   ·   Display location: Primary Menu"),
        dict(title="Give the shop manager the right role", where="Users > Add User",
             body=("Add Daniel Koh with the Shop manager role. A Shop manager can run products, orders and coupons but "
                   "cannot install plugins or change users — that is your permissions policy (K1)."),
             value="Username: daniel.koh · Email: daniel.koh@harbourandco.example · Role: Shop manager",
             expect="Users lists two people: you (Administrator) and Daniel Koh (Shop manager)."),
     ],
     verify=["WooCommerce > Settings > General shows the Ayer Rajah address, Singapore dollar and shop-base customer location",
             "Tax > Standard rates has SG · 9% · GST, and prices are entered inclusive of tax",
             "Storefront and Harbour & Co Toolkit are active",
             "The front page is the AI-designed Home page with the New arrivals grid",
             "Daniel Koh is a Shop manager, not an Administrator"],
     trouble=[("The wizard did not open", "Go to WooCommerce > Home; the task list carries the same steps. Or open WooCommerce > Settings directly."),
              ("Prices show without GST (e.g. $42.11 instead of $45.90)", "Set WooCommerce > Settings > General > Default customer location to 'Shop country/region'."),
              ("Upload Plugin says 'The link you followed has expired'", "The zip is larger than the upload limit — ask the trainer, or upload via the Activities folder link on the LMS."),
              ("The HTML shows as text on the page", "You pasted into a Paragraph block. Delete it and paste into a Custom HTML block."),
              ("'This block contains unexpected or invalid content'", "Click Attempt recovery, or insert the pattern again from + > Patterns > Harbour & Co.")],
     challenge="Ask ChatGPT for an About Us page that meets E-E-A-T (founder byline, first-hand story, real address) and publish it at /about-us/.",
     pp=1),

# ====================================================================== LAB 2
dict(num=2, slug="lab-02-ai-product-photos-and-copy", phase=1, topic=2, lu="LU2", minutes=9, icon="camera",
     short="AI product photos & copy",
     title="Shoot and Write a Product with AI",
     hook="ChatGPT makes the product photo and writes the copy. You publish the Classic Cotton T-Shirt.",
     lo="ELO2a · A6, K2",
     objective="Edit and curate product web content on the WooCommerce CMS (A6, K2, K4).",
     scenario=("Harbour & Co's best-seller, the Classic Cotton T-Shirt, has no photo and no copy. A photo shoot costs "
               "S$800 and takes a week. You have nine minutes and ChatGPT. Generate an on-brand product photo, write the "
               "description from the spec sheet, and publish the product."),
     deliverables=["An AI-generated product photo that follows the brand photography rules",
                   "A short description (under 30 words) and a long description written by AI, checked by you",
                   "The Classic Cotton T-Shirt published: S$29.90, sale S$24.90, SKU, stock 50, category, tags, image, alt text"],
     ai="ChatGPT generates the product photo and drafts the short and long descriptions.",
     human="You reject any photo or sentence that breaks the brand brief, and you enter the facts (price, SKU, stock) yourself.",
     plugins=[("WooCommerce (from Lab 1)", "Already active")],
     kit=[("data/brand-brief.txt", "Brand voice and photography rules"),
          ("data/product-spec-TSHIRT-CLASSIC-001.txt", "The facts AI must use — fabric, fit, care, price"),
          ("templates/product-description-template.html", "The long-description structure (hook · fabric & fit · size guide · care)"),
          ("assets/images/TSHIRT-CLASSIC-001.jpg", "Starter image — use it if image generation is slow"),
          ("assets/images/CAP-COTTON-001.jpg", "Starter image for the stretch challenge"),
          ("assets/descriptions/TSHIRT-CLASSIC-001.txt", "Reference copy — compare after you write yours")],
     flow=[("file", "Spec sheet in", "Attach the brand brief and product spec.", "human"),
           ("image", "AI shoots the photo", "ChatGPT generates a 1:1 flat-lay on sand.", "ai"),
           ("pen", "AI writes the copy", "Short and long description from facts only.", "ai"),
           ("eyecheck", "You fact-check", "Delete anything the spec does not say.", "human"),
           ("cart", "Publish", "Products > Add new product with every field filled.", "human")],
     check="The product page shows your AI photo, the short description beside it, S$24.90 sale price and the Apparel > Shirts category.",
     steps=[
        dict(title="Generate the product photo", where=CHATGPT,
             body="Attach data/brand-brief.txt and data/product-spec-TSHIRT-CLASSIC-001.txt, then paste the prompt. Download the image you like.",
             prompt=("ROLE: You are a fashion product photographer.\n"
                     "CONTEXT: Harbour & Co (brand brief attached) sells the Classic Cotton T-Shirt (spec attached): a white, "
                     "relaxed-fit 180 gsm combed-cotton tee.\n"
                     "TASK: Create ONE square (1:1) product photo for the online store.\n"
                     "CONSTRAINTS: Flat lay, viewed from directly above, on a warm sand (#EFE6D8) linen background. Soft "
                     "daylight from the left, gentle shadow, no harsh flash. The tee is neatly folded at the sleeves. No "
                     "people, no text, no logos, no props except one small sprig of green leaves in a corner.\n"
                     "FORMAT: Generate the image."),
             expect="A square, on-brand flat-lay photo. If it takes too long, use assets/images/TSHIRT-CLASSIC-001.jpg."),
        dict(title="Write the descriptions from the facts", where="Same ChatGPT chat",
             prompt=("ROLE: You are Harbour & Co's copywriter.\n"
                     "CONTEXT: Use ONLY the facts in the attached product spec and the voice rules in the brand brief.\n"
                     "TASK: Write (a) a product SHORT description of at most 30 words, and (b) a LONG description that follows "
                     "this structure: a 2-sentence hook; 'Fabric & fit'; 'Size guide' as a small table S–XL with chest width in cm "
                     "from the spec; 'Care'.\n"
                     "CONSTRAINTS: " + RULES + " No claims about cooling, sweat or sustainability.\n"
                     "FORMAT: Two headed sections: SHORT DESCRIPTION and LONG DESCRIPTION (Markdown)."),
             expect="Copy that only uses spec facts. Compare with assets/descriptions/TSHIRT-CLASSIC-001.txt."),
        dict(title="Fact-check before you paste", where="You",
             body=("Read every sentence against the spec. Delete adjectives the brief bans and any fact you cannot find in the "
                   "spec. This check is the content guideline a CMS policy enforces."),
             value="✓ fabric 180 gsm combed cotton   ✓ relaxed unisex fit   ✓ pre-shrunk   ✗ 'cooling'   ✗ 'eco-friendly'"),
        dict(title="Create the product", where="Products > Add new product",
             body="Enter the title, paste the LONG description into the editor and the SHORT description into 'Product short description'.",
             value="Title: Classic Cotton T-Shirt"),
        dict(title="Price, SKU and stock", where="Product data > General / Inventory / Shipping",
             body="Leave the type as Simple product. Enter the prices, then the SKU; tick the stock-tracking box and set the quantity. Add weight.",
             value="Regular price 29.90 · Sale price 24.90\nSKU TSHIRT-CLASSIC-001 · Track stock quantity ✓ · Quantity 50\nWeight 0.2 kg · Dimensions 30 × 20 × 2 cm"),
        dict(title="Category and tags", where="Product categories / Product tags (right sidebar)",
             body="Add the category Apparel, then a child category Shirts under it, and tick Shirts. Add three tags.",
             value="Category: Apparel > Shirts   ·   Tags: cotton, unisex, casual"),
        dict(title="Product image and alt text", where="Product image > Set product image",
             body=("Upload your AI photo. In the Media panel fill Alternative Text with a plain description a screen reader "
                   "can read — this also feeds image search in Lab 5."),
             value="Alt text: White Harbour & Co classic cotton t-shirt laid flat on a sand background"),
        dict(title="Publish and view it as a customer", where="Publish > View product",
             body="Publish, then open the product in a private window. Check photo, price, short description, tabs, category and tags.",
             expect="S$29.90 struck through, S$24.90 sale price, your photo and copy, Apparel > Shirts in the breadcrumb."),
     ],
     verify=["The product photo is AI-generated (or the starter image) and follows the brand photo rules",
             "Short description ≤ 30 words; long description uses only spec facts",
             "Regular S$29.90, sale S$24.90, SKU TSHIRT-CLASSIC-001, stock 50",
             "Category Apparel > Shirts and tags cotton, unisex, casual",
             "Alt text filled on the product image"],
     trouble=[("ChatGPT refuses or is slow to make images", "Use the starter image in assets/images/ and continue — the copy step does not depend on it."),
              ("The image has text or a logo on it", "Reply: 'Regenerate with no text, no logos, nothing printed on the shirt.'"),
              ("The sale price does not show", "Check the sale price is lower than the regular price and that no sale schedule dates are set in the future.")],
     challenge="Repeat for the Cotton Cap (CAP-COTTON-001, S$19.90, Accessories) and ask ChatGPT for three photo variations — pick the one that best matches the brief.",
     pp=2),

# ====================================================================== LAB 3
dict(num=3, slug="lab-03-ai-builds-the-catalogue", phase=1, topic=2, lu="LU2", minutes=9, icon="layers",
     short="AI builds the catalogue",
     title="Let AI Build the New-Season Catalogue",
     hook="Rachel's WhatsApp notes become a WooCommerce CSV. Import it, add the polo's six variations, link the up-sells.",
     lo="ELO2b · A4, K4",
     objective="Ensure smooth maintenance and consistent bulk updates of the product catalogue (A4, K2, K4).",
     scenario=("The Resort Linen pieces arrive next week. Rachel's product details are scattered WhatsApp messages. "
               "Typing four products by hand invites typos in SKUs and prices. ChatGPT turns her notes into an "
               "import-ready CSV; you import it with the core range, build the Premium Polo's size and colour variations, "
               "and link up-sells so customers see the next-best item."),
     deliverables=["harbour-co-new-season.csv generated by AI from the supplier notes and checked by you",
                   "Nine products imported by CSV into Apparel > Shirts, Apparel > Bottoms, Apparel > Outerwear and Accessories",
                   "The Premium Polo Shirt as a variable product: 3 sizes × 2 colours = 6 priced, stocked variations",
                   "Up-sell and cross-sell links on the Classic Cotton T-Shirt"],
     ai="ChatGPT converts messy notes into a CSV with WooCommerce's exact column headers.",
     human="You check SKUs, prices and stock against the notes before importing — the importer will not.",
     plugins=[("WooCommerce product CSV importer", "Built in — Products > All Products > Import")],
     kit=[("data/brand-brief.txt", "Brand brief"),
          ("data/supplier-notes.txt", "Rachel's WhatsApp notes for the four new-season products"),
          ("data/harbour-co-products.csv", "Core range — five products, ready to import"),
          ("data/harbour-co-new-season-reference.csv", "Reference answer — import this if your AI CSV fails"),
          ("data/polo-variations.csv", "The six polo variations: size, colour, SKU, price"),
          ("assets/images/", "Starter images for every catalogue product"),
          ("assets/descriptions/", "Reference copy for every catalogue product")],
     flow=[("file", "Notes in", "Attach supplier-notes.txt.", "human"),
           ("wand", "AI writes the CSV", "Exact WooCommerce headers, one row per product.", "ai"),
           ("eyecheck", "You check it", "SKU, price, sale price, stock, category against the notes.", "human"),
           ("download", "Import", "Core CSV + AI CSV through the importer.", "human"),
           ("layers", "Variations", "Polo: Size × Colour, generated and priced.", "human"),
           ("link", "Link products", "Up-sells and cross-sells.", "human")],
     check="All Products lists 11 products, the polo shows S$39.90 – S$41.90, and Apparel has Shirts, Bottoms and Outerwear under it.",
     steps=[
        dict(title="Turn the supplier notes into a CSV", where=CHATGPT,
             body="Attach data/supplier-notes.txt and data/brand-brief.txt, then paste the prompt.",
             prompt=("ROLE: You are an eCommerce catalogue manager who prepares WooCommerce imports.\n"
                     "CONTEXT: The attached supplier notes list four new Harbour & Co products. The brand brief sets the voice.\n"
                     "TASK: Produce a CSV for the WooCommerce product importer, one row per product.\n"
                     "CONSTRAINTS: Use exactly these headers in this order: Type,SKU,Name,Published,Short description,"
                     "Regular price,Sale price,Categories,Tags,In stock?,Stock,Weight (kg)\n"
                     "Type = simple. Published = 1. In stock? = 1. Categories use ' > ' for hierarchy, e.g. Apparel > Bottoms. "
                     "Weight in kg (250g = 0.25). Prices are numbers with no S$ sign. Leave Sale price empty when there is no promo. "
                     "Short description ≤ 25 words in the brand voice, built only from the notes. Wrap any field containing a "
                     "comma in double quotes. Tag every linen or resort item with 'resort'.\n"
                     "FORMAT: One CSV code block only, then a table listing each SKU with its price and stock so I can check them."),
             expect="Four rows. Save the code block as harbour-co-new-season.csv (UTF-8)."),
        dict(title="Check the CSV against the notes", where="You (a spreadsheet or text editor)",
             body="Compare each SKU, price, sale price, stock and category with the notes. Fix mistakes in the file, not in ChatGPT.",
             value="RESORT-SHIRT-001 59.90 · 30\nTROUSER-LINEN-001 69.90 · 30 · Apparel > Bottoms\nSKIRT-MIDI-001 54.90 / sale 46.90 · 25\nBAG-RATTAN-001 45.90 · 20 · Accessories"),
        dict(title="Import the core range", where="Products > All Products > Import",
             body="Choose data/harbour-co-products.csv, click Continue, review the column mapping, then Run the importer.",
             expect="'Import complete! 5 products imported.'"),
        dict(title="Import your AI-generated CSV", where="Products > All Products > Import",
             body="Repeat with harbour-co-new-season.csv. If the importer rejects it, import data/harbour-co-new-season-reference.csv instead and compare the two files to see why.",
             expect="4 products imported; Apparel > Bottoms is created automatically."),
        dict(title="Create the variable polo", where="Products > Add new product",
             body="Title Premium Polo Shirt. In Product data change Simple product to Variable product.",
             value="Title: Premium Polo Shirt   ·   Product data: Variable product   ·   Category: Apparel > Shirts"),
        dict(title="Add Size and Colour attributes", where="Product data > Attributes",
             body="Add a custom attribute Size, then Colour. Tick 'Used for variations' on both and Save attributes.",
             value="Size:  S | M | L\nColour:  Black | White"),
        dict(title="Generate and price the six variations", where="Product data > Variations",
             body="Click Generate variations. Expand each one and enter its SKU, price and stock (see data/polo-variations.csv). Set the default form values to M / Black. Publish.",
             value="POLO-S-BLK 39.90 · POLO-M-BLK 39.90 · POLO-L-BLK 41.90\nPOLO-S-WHT 39.90 · POLO-M-WHT 39.90 · POLO-L-WHT 41.90   ·   Stock 25 each",
             expect="The product page shows S$39.90 – S$41.90 and Size / Colour dropdowns."),
        dict(title="Link up-sells and cross-sells", where="Classic Cotton T-Shirt > Product data > Linked Products",
             body="Up-sell the more premium polo on the product page; cross-sell the cap and tote in the cart. Update.",
             value="Upsells: Premium Polo Shirt   ·   Cross-sells: Cotton Cap, Canvas Tote Bag"),
        dict(title="Ask AI for a catalogue audit", where="Same ChatGPT chat",
             body="Export the catalogue (Products > All Products > Export > Generate CSV), attach the file and paste the prompt.",
             prompt=("ROLE: You are a catalogue QA analyst.\nCONTEXT: The attached file is Harbour & Co's full product export.\n"
                     "TASK: Find maintenance problems: missing images, missing short descriptions, duplicate or malformed SKUs, "
                     "products with no category or still in 'Uncategorized', sale prices higher than regular prices, stock of 0.\n"
                     "FORMAT: A table: SKU · problem · fix. Then the three fixes that matter most for customers."),
             expect="A short fix list — most rows will say 'no image' until you add the starter images."),
     ],
     verify=["Nine CSV-imported products plus the T-shirt and polo appear in All Products",
             "Categories: Apparel > Shirts, Apparel > Bottoms, Apparel > Outerwear and Accessories",
             "The polo has six variations, each with SKU, price and stock",
             "The T-shirt up-sells the polo and cross-sells the cap and tote"],
     trouble=[("Importer: 'Invalid file type'", "Save as .csv (UTF-8). In Excel use 'CSV UTF-8 (Comma delimited)'."),
              ("Columns land in the wrong fields", "On the mapping screen choose the right WooCommerce field for each column, or fix the header spelling."),
              ("'Import complete' but 0 products imported", "You ticked 'Update existing products'. That option only updates SKUs already in the store and skips new ones — untick it for a first import."),
              ("A variation is missing from the dropdown", "Every variation needs its own price. Expand it and enter the Regular price."),
              ("Cotton Cap is not in the cross-sell search", "Create it first (the stretch challenge) or pick another accessory.")],
     challenge="Add the starter images to the nine imported products and ask ChatGPT to write a 2-line category description for Apparel > Bottoms.",
     pp=3),

# ====================================================================== LAB 4
dict(num=4, slug="lab-04-ai-policies-payments-shipping", phase=1, topic=3, lu="LU3", minutes=18, icon="shield",
     short="Policies, payments & shipping",
     title="AI Drafts the Policies, You Switch On Payments and Shipping",
     hook="ChatGPT drafts the privacy, returns, shipping and payment pages. You make the checkout keep every promise.",
     lo="ELO3 · A3, K3 (with A1, K1)",
     objective="Recommend and configure payment and shipping methods that improve customer experience (A3, K3).",
     scenario=("Customers will not pay a store that hides its rules. Harbour & Co needs four pages before launch — Privacy "
               "Policy (Singapore PDPA), Returns & Refunds, Shipping & Delivery and Payment Methods — and a checkout that "
               "matches them: PayNow or bank transfer, pay at pickup, S$5 delivery, free above S$100, free studio pickup."),
     deliverables=["Four AI-drafted policy pages, checked against the brand promises and published",
                   "Privacy and Terms pages linked in Settings so checkout shows them",
                   "Payments: Direct bank transfer (PayNow) and Pay at pickup enabled",
                   "Shipping zone Singapore: flat rate S$5, free shipping from S$100, local pickup",
                   "A 'Customer care' footer menu linking the four policies"],
     ai="ChatGPT drafts every policy page from the brand promises in the brief.",
     human="You check every promise matches the settings you configure — and you flag the drafts for the owner's legal review.",
     plugins=[("WooCommerce (from Lab 1)", "Offline payment methods are built in")],
     kit=[("data/brand-brief.txt", "Brand promises: delivery, returns, payment"),
          ("data/policy-facts.txt", "The facts every policy must state: fees, days, contact, PDPA officer"),
          ("templates/privacy-policy.html", "Reference draft — Privacy Policy (PDPA)"),
          ("templates/returns-and-refunds.html", "Reference draft — Returns & Refunds"),
          ("templates/shipping-and-delivery.html", "Reference draft — Shipping & Delivery"),
          ("templates/payment-methods.html", "Reference draft — Payment Methods"),
          ("templates/terms-and-conditions.html", "Reference draft — Terms and Conditions")],
     flow=[("file", "Facts in", "Attach brand brief + policy facts.", "human"),
           ("pen", "AI drafts 4 policies", "Privacy (PDPA), returns, shipping, payments.", "ai"),
           ("scale", "You check promises", "Fees, days and methods must match settings.", "human"),
           ("coins", "Payments", "PayNow / bank transfer + pay at pickup.", "human"),
           ("box", "Shipping zone", "S$5 flat · free ≥ S$100 · pickup.", "human"),
           ("cart", "Test checkout", "See every option and policy link.", "human")],
     check="Checkout shows three delivery options, two payment methods, and links to the Privacy Policy and Terms.",
     steps=[
        dict(title="Draft the four policy pages", where=CHATGPT,
             body="Attach data/brand-brief.txt and data/policy-facts.txt, then paste the prompt.",
             prompt=("ROLE: You are an eCommerce operations writer for small Singapore retailers.\n"
                     "CONTEXT: Harbour & Co (brief attached). The attached policy facts are the ONLY source of fees, days and contacts.\n"
                     "TASK: Draft four customer-facing pages: 1) Privacy Policy aligned to Singapore's Personal Data Protection "
                     "Act 2012 (PDPA) — what we collect at checkout, why, who we share it with (payment and delivery partners), "
                     "retention, the customer's access and correction rights, our Data Protection Officer contact; 2) Returns & "
                     "Refunds; 3) Shipping & Delivery; 4) Payment Methods.\n"
                     "CONSTRAINTS: Plain English, short headed sections, under 350 words per page. Use only the facts given — if "
                     "a fact is missing write [TO CONFIRM]. " + RULES + "\n"
                     "FORMAT: Four Markdown sections, each starting with the page title as a # heading."),
             expect="Four pages. Any [TO CONFIRM] marks a fact Rachel must supply."),
        dict(title="Check every promise", where="You",
             body="Tick each number against policy-facts.txt. The page and the checkout must say the same thing.",
             value="Delivery S$5 islandwide · free from S$100 · 2–4 working days\nReturns 14 days · unworn with tags · refund in 5–7 working days\nPickup free at 71 Ayer Rajah Crescent, Tue–Sun 11am–7pm"),
        dict(title="Publish the four pages", where="Pages > Add Page",
             body=("Create Privacy Policy, Returns & Refunds, Shipping & Delivery and Payment Methods. Paste the Markdown — the "
                   "block editor turns # headings and lists into blocks. Publish each."),
             value="WordPress already has a draft 'Privacy Policy' page — open it from Pages and replace its content."),
        dict(title="Link privacy and terms to checkout", where="Settings > Privacy · WooCommerce > Settings > Advanced",
             body=("In Settings > Privacy select your Privacy Policy page. In WooCommerce > Settings > Advanced > Page setup "
                   "set Terms and conditions to Returns & Refunds (or a Terms page from the challenge). Save."),
             expect="Checkout now shows the privacy notice and a terms checkbox."),
        dict(title="Switch on PayNow / bank transfer", where="WooCommerce > Settings > Payments > Take offline payments",
             body="Enable Direct bank transfer, then Manage it and rename it so customers recognise it. Add the account details.",
             value="Title: PayNow or bank transfer\nInstructions: PayNow to UEN 201900000H (Harbour & Co Pte Ltd). Use your order number as the reference.\nAccount: Harbour & Co Pte Ltd · DBS · 000-000000-0 (training data)"),
        dict(title="Switch on pay at pickup", where="WooCommerce > Settings > Payments > Take offline payments",
             body="Enable Cash on delivery, rename it, and limit it to local pickup so nobody expects a courier to collect cash.",
             value="Title: Pay at pickup (cash or card)   ·   Enable for shipping methods: Local pickup"),
        dict(title="Build the Singapore shipping zone", where="WooCommerce > Settings > Shipping > Add zone",
             body="Name the zone, choose the region, then add three shipping methods and set each one.",
             value="Zone name: Singapore · Zone regions: Singapore\n1) Flat rate — Tax status: Taxable · Cost 4.59  (shipping costs are entered EXCLUDING GST: 4.59 + 9% = S$5.00)\n2) Free shipping — Free shipping requires: A minimum order amount · 100.00\n3) Local pickup — Name: Studio pickup (71 Ayer Rajah Crescent) · Cost: blank (free)"),
        dict(title="Add the Customer care footer menu", where="Appearance > Menus",
             body=("Create a menu called Customer care with the four policy pages. Then Appearance > Widgets > Footer Column 2 "
                   "> + > Navigation Menu > Customer care. Update."),
             value="Menu: Customer care → Shipping & Delivery · Returns & Refunds · Payment Methods · Privacy Policy"),
        dict(title="Test the checkout as a customer", where="Private browser window",
             body="Add the T-shirt to the cart, go to Checkout, enter a Singapore address (fill City: Singapore — checkout rejects a blank city) and look — do not place the order yet.",
             expect="Flat rate S$5.00, Local pickup, and (once the cart passes S$100) Free shipping; PayNow or bank transfer; Pay at pickup; policy links."),
     ],
     verify=["Four policy pages are published and in the Customer care footer menu",
             "Privacy page is set in Settings > Privacy; a Terms page is set in WooCommerce > Advanced",
             "Two payment methods are enabled with customer-friendly titles",
             "The Singapore zone has flat rate S$5, free shipping from S$100 and local pickup",
             "The checkout options match what the policy pages promise"],
     trouble=[("No shipping options at checkout", "The address must be in Singapore (inside the zone) and each method must be enabled in the zone."),
              ("Free shipping never appears", "The cart total must reach S$100 after any coupon; check 'Requires: A minimum order amount'."),
              ("Pay at pickup shows for delivery orders", "Set 'Enable for shipping methods' to Local pickup only."),
              ("Flat rate shows S$5.45, not S$5.00", "Shipping costs are entered excluding tax. Enter 4.59 with Tax status Taxable, or 5.00 with Tax status None.")],
     challenge="Ask ChatGPT for Terms and Conditions using the same facts, publish it, and point WooCommerce > Advanced > Terms and conditions at it.",
     pp=4),

# ====================================================================== LAB 5
dict(num=5, slug="lab-05-orders-refunds-ai-replies", phase=1, topic=4, lu="LU4", minutes=18, icon="clipboard",
     short="Orders, refunds & AI replies",
     title="Run a Day of Orders — Refund, Restock, Reply with AI",
     hook="Take an order with WELCOME10, refund a damaged item with restocking, and send a reply ChatGPT drafted.",
     lo="ELO4 · A5, K5",
     objective="Highlight and resolve issues related to sales, stock, refunds and promotions (A5, K5).",
     scenario=("Launch morning. Tan Wei Ling orders a polo and a tote using the welcome coupon, then emails: the tote's "
               "strap stitching came loose. Daniel is off sick, so you run the shop: process the order, refund the tote "
               "and put it back in stock, and send her a reply that sounds like Harbour & Co — drafted by AI, approved by you."),
     deliverables=["WELCOME10 coupon: 10% off, minimum spend S$50, one use per customer",
                   "A test order placed at checkout with WELCOME10 and moved from Processing to Completed",
                   "The tote refunded with 'Restock refunded items' ticked",
                   "An AI-drafted, human-approved note to the customer on the order",
                   "A manual phone order created for a walk-in customer"],
     ai="ChatGPT drafts the customer reply and an out-of-stock message.",
     human="You decide the refund, check the amount, edit the reply and press send.",
     plugins=[("WooCommerce (from Lab 1)", "Orders, coupons and refunds are built in")],
     kit=[("data/brand-brief.txt", "Voice for customer replies"),
          ("data/customer-tan-wei-ling.txt", "The mock customer, her order and her complaint email"),
          ("data/order-issues.csv", "Five realistic order issues to triage"),
          ("templates/customer-replies.txt", "Reference replies: refund, out of stock, delayed delivery")],
     flow=[("tag", "Coupon", "WELCOME10 with rules.", "human"),
           ("cart", "Test order", "Checkout as Tan Wei Ling.", "human"),
           ("alert", "Issue arrives", "Damaged tote strap.", "human"),
           ("loop", "Refund + restock", "Refund the tote, stock goes back up.", "human"),
           ("chat", "AI drafts the reply", "Apology, refund amount, timing.", "ai"),
           ("send", "You approve & send", "Order note → Note to customer.", "human")],
     check="The order shows WELCOME10, a refund for the tote, a stock-increase order note, and your note to the customer.",
     steps=[
        dict(title="Create the WELCOME10 coupon", where="Marketing > Coupons > Add coupon",
             body="Enter the code and set the rules on each tab. Publish.",
             value="Code: WELCOME10 · Discount type: Percentage discount · Amount: 10\nUsage restriction: Minimum spend 50\nUsage limits: Usage limit per user 1"),
        dict(title="Place the test order", where="Private browser window (as the customer)",
             body="Add a Premium Polo (M / Black) and a Canvas Tote Bag. At checkout apply WELCOME10, use Tan Wei Ling's details and pay with PayNow or bank transfer.",
             value="Tan Wei Ling · tan.weiling@example.com · 8 Marina Boulevard, #12-04 · City: Singapore · Postcode 018981",
             expect="Subtotal S$64.80 · WELCOME10 −S$6.49 · Flat rate S$5.00 · Total S$63.32 (includes GST) · order status On hold."),
        dict(title="Move the order through its statuses", where="WooCommerce > Orders > the order",
             body="Bank transfer orders arrive On hold. Mark it Processing when the PayNow money lands, then Completed once shipped. Update each time.",
             value="On hold → Processing (payment received) → Completed (shipped)"),
        dict(title="Draft the reply with AI", where=CHATGPT,
             body="Attach data/brand-brief.txt and data/customer-tan-wei-ling.txt, then paste the prompt.",
             prompt=("ROLE: You are Harbour & Co's customer-care lead.\n"
                     "CONTEXT: Tan Wei Ling's email and order are attached. We will refund the Canvas Tote Bag in full to her "
                     "original payment method within 5–7 working days and she does not need to post it back.\n"
                     "TASK: Draft a reply to her.\n"
                     "CONSTRAINTS: Under 120 words. Apologise once, state the refund amount (S$24.90 less her share of the "
                     "10% coupon = S$22.41) and timing, thank her for the photo, no discount bribes, sign off as Harbour & Co "
                     "Customer Care. " + RULES + "\n"
                     "FORMAT: Plain text, ready to paste."),
             expect="A short, warm reply with the exact refund figure. Edit anything that over-promises."),
        dict(title="Refund the tote and restock it", where="WooCommerce > Orders > the order > Refund",
             body="Enter quantity 1 against the Canvas Tote Bag, tick 'Restock refunded items', give the reason, and click Refund manually.",
             value="Refund quantity: 1 × Canvas Tote Bag · Restock refunded items ✓ · Reason: strap stitching loose",
             expect="A red refund line, and an order note 'Item #… stock increased from 59 to 60'."),
        dict(title="Send your approved reply", where="Order notes (right sidebar)",
             body="Paste your edited reply, choose Note to customer, and click Add. WooCommerce emails it and keeps it on the order record.",
             value="Add note → Note to customer → Add"),
        dict(title="Enter a phone order by hand", where="WooCommerce > Orders > Add order",
             body="A walk-in customer phoned: one Linen Summer Shirt for local pickup. Add the customer, the product and the Local pickup shipping line, then Create.",
             expect="A new Pending payment order you can email to the customer for payment."),
        dict(title="Triage the rest of the inbox with AI", where="Same ChatGPT chat",
             body="Attach data/order-issues.csv and paste the prompt.",
             prompt=("ROLE: You are a WooCommerce store manager.\nCONTEXT: The attached CSV lists five customer issues.\n"
                     "TASK: For each, give the order status to set, the WooCommerce action (refund, restock, edit order, "
                     "coupon, note) and a one-line customer reply.\nFORMAT: A table: issue · status · action · reply."),
             expect="A triage table you can act on — check each action is possible in WooCommerce."),
     ],
     verify=["WELCOME10 exists with minimum spend S$50 and one use per customer",
             "The test order used WELCOME10 and reached Completed",
             "The tote is refunded and its stock went back up",
             "The order carries your note to the customer",
             "A manual order exists for the phone customer"],
     trouble=[("'The minimum spend for this coupon is S$50.00'", "The cart must reach S$50 before the discount — add the tote."),
              ("Refund button is missing", "Refunds are available once the order is Processing or Completed."),
              ("Stock did not go back up", "'Restock refunded items' was not ticked — adjust stock in the product's Inventory tab.")],
     challenge="Ask ChatGPT for a polite 'back in stock soon' message, then set the Classic Denim Jacket stock to 0 and check how the product page reports it.",
     pp=5),

# ====================================================================== LAB 6
dict(num=6, slug="lab-06-ai-seo", phase=2, topic=5, lu="LU5", minutes=9, icon="search",
     short="SEO with AI",
     title="Get Found — AI Writes the SEO, You Approve It",
     hook="Keywords from ChatGPT, meta titles under 60 characters, descriptions under 155, alt text on every image.",
     lo="ELO5 · A2, K6 (with A4, A6)",
     objective="Maintain web content that search engines and AI answers can find, and set the search metrics you will track (A4, A6, K2).",
     scenario=("The store works, but nobody can find it. 'Linen shirt singapore' should land on Harbour & Co, not a "
               "marketplace. You ask ChatGPT for buyer keywords, map one keyword to each page, write meta titles and "
               "descriptions in All in One SEO, fill the alt text, and check the sitemap Google will crawl."),
     deliverables=["A keyword map: one primary keyword per page, from AI research checked by you",
                   "Meta title (≤ 60 characters) and meta description (≤ 155 characters) on the home page and three products",
                   "Alt text on every product image",
                   "The XML sitemap live at /sitemap.xml"],
     ai="ChatGPT researches buyer keywords and writes titles, descriptions and alt text to the character limits.",
     human="You choose the keyword for each page and approve the wording — AI cannot see your rankings.",
     plugins=[("All in One SEO (AIOSEO)", "Plugins > Add Plugin > search 'All in One SEO' > Install Now > Activate")],
     kit=[("data/brand-brief.txt", "Brand brief"),
          ("data/keyword-seeds.txt", "Market, pages to rank, seed terms"),
          ("data/keyword-map-template.csv", "Fill in: page · primary keyword · title · description"),
          ("data/seo-meta-reference.csv", "Reference answer for all 12 products"),
          ("data/product-catalogue.csv", "Every product with its short description — context for the prompts")],
     flow=[("search", "AI finds keywords", "Buyer-intent terms for Singapore.", "ai"),
           ("target", "You map them", "One keyword per page — no two pages compete.", "human"),
           ("pen", "AI writes the meta", "Titles ≤ 60, descriptions ≤ 155.", "ai"),
           ("gear", "Apply in AIOSEO", "Post title, meta description, focus keyphrase.", "human"),
           ("image", "Alt text", "Describe every product image.", "human"),
           ("globe", "Sitemap", "Check /sitemap.xml is live.", "human")],
     check="The AIOSEO snippet preview for the Resort Linen Camp Shirt shows a keyword-led title under 60 characters and a description under 155.",
     steps=[
        dict(title="Install All in One SEO", where="Plugins > Add Plugin",
             body="Search for All in One SEO, Install Now, Activate. When its setup wizard opens, click 'Go back to the Dashboard' — the defaults are fine.",
             expect="An All in One SEO menu appears, and an 'AIOSEO Settings' panel appears under each product."),
        dict(title="Research buyer keywords", where=CHATGPT,
             body="Attach data/keyword-seeds.txt and data/brand-brief.txt, then paste the prompt.",
             prompt=("ROLE: You are an SEO strategist for Singapore fashion retailers.\n"
                     "CONTEXT: Keyword seeds and the brand brief are attached. Pages to rank: Home, Resort Linen Camp Shirt, "
                     "Linen Wide-Leg Trousers, Classic Cotton T-Shirt.\n"
                     "TASK: Suggest 12 buyer-intent keywords and assign ONE primary keyword to each page so no two pages compete.\n"
                     "CONSTRAINTS: Singapore searchers, English. Prefer specific, high-relevance, lower-competition phrases. Mark "
                     "each as transactional or commercial. Do not include competitor brand names. You cannot see live search "
                     "volumes — say so and rate volume as an estimate only.\n"
                     "FORMAT: Table 1: keyword · intent · estimated volume (low/med/high) · why. Table 2: page · primary keyword."),
             expect="A keyword table and a page map. Copy the map into data/keyword-map-template.csv."),
        dict(title="Write the meta titles and descriptions", where="Same ChatGPT chat",
             prompt=("TASK: For each page in your map, write a meta title and a meta description.\n"
                     "CONSTRAINTS: Title ≤ 60 characters, primary keyword first, then '| Harbour & Co'. Description ≤ 155 "
                     "characters, includes the keyword naturally, states one concrete fact (fabric, price or delivery) and ends "
                     "with a reason to click. Count the characters and show the count. " + RULES + "\n"
                     "FORMAT: Table: page · meta title · chars · meta description · chars."),
             expect="Every title ≤ 60 and description ≤ 155 — check the counts yourself."),
        dict(title="Apply them to the products", where="Products > edit product > AIOSEO Settings (below the editor)",
             body=("Open the Resort Linen Camp Shirt. On the Appearance tab, under Search Appearance, replace the Product Title "
                   "and Meta Description with yours. On the Optimization tab enter the Focus Keyphrase. Update. Repeat for the "
                   "trousers and the T-shirt. (AIOSEO also has an AI Copilot tab — compare its suggestion with ChatGPT's.)"),
             value="Appearance > Product Title: Resort Linen Camp Shirt, Palm Print | Harbour & Co\nAppearance > Meta Description: Relaxed camp-collar shirt in 150 gsm European linen …\nOptimization > Focus Keyphrase: linen camp shirt singapore",
             expect="The SERP Preview shows your title and description; counters read under 600 pixels and under 160 characters."),
        dict(title="Set the home page meta", where="All in One SEO > Search Appearance > Global Settings",
             body="Set the Home Page Title and Meta Description from your table. Save Changes."),
        dict(title="Write alt text for every image", where="Same ChatGPT chat, then Media > Library",
             prompt=("TASK: Write alt text for each Harbour & Co product image: what the image shows, colour, product name.\n"
                     "CONSTRAINTS: ≤ 125 characters, no 'image of', no keyword stuffing.\nFORMAT: Table: SKU · alt text."),
             body="In Media > Library open each image and paste its Alternative Text.",
             expect="Every product image has alt text."),
        dict(title="Check the sitemap", where="All in One SEO > Sitemaps",
             body="Confirm 'Enable Sitemap' is on, then click Open Sitemap. Products, pages and product categories should be listed.",
             value="https://YOUR-SITE/sitemap.xml"),
     ],
     verify=["AIOSEO is active",
             "Home page and three products carry keyword-led titles ≤ 60 characters and descriptions ≤ 155",
             "Each of the four pages targets a different primary keyword",
             "Every product image has alt text",
             "/sitemap.xml lists products and pages"],
     trouble=[("No AIOSEO Settings panel on the product", "Open Screen Options at the top of the editor and tick AIOSEO Settings."),
              ("The snippet preview shows the old title", "Click Update, then reload — the preview reads the saved value."),
              ("ChatGPT's counts are wrong", "Trust AIOSEO's counters: the title must stay under 600 pixels (about 60 characters), the description under 160 characters.")],
     challenge="Ask ChatGPT for an FAQ block for the Resort Linen Camp Shirt (AEO) and add it to the long description.",
     pp=6),

# ====================================================================== LAB 7
dict(num=7, slug="lab-07-ai-digital-marketing", phase=3, topic=5, lu="LU5", minutes=9, icon="megaphone",
     short="Digital marketing with AI",
     title="Launch the Resort Linen Drop — Social, Newsletter, Results",
     hook="AI writes the posts and the newsletter; RESORT15 and UTM tags prove which one sold.",
     lo="ELO5 · A2, K6, K7 (with A5, A6)",
     objective="Develop and review the metrics that measure whether the store and its campaign are performing (A2, K6, K7).",
     scenario=("The Resort Linen Drop goes live today. Rachel wants an Instagram post, a Facebook post and a newsletter "
               "— and proof of what worked. You create the RESORT15 coupon, ask ChatGPT for the posts, the post image and "
               "the newsletter, tag every link, place a test order through the Instagram link, and read the results."),
     deliverables=["RESORT15: 15% off the four Resort Linen pieces, 14 days, one use per customer",
                   "An Instagram post and a Facebook post (caption, hashtags, image) drafted by AI and approved by you",
                   "A MailPoet newsletter with UTM-tagged links",
                   "A test order through the Instagram link showing its source in the order",
                   "A one-page results review: three metrics, what they mean, what to change"],
     ai="ChatGPT writes the captions, generates the post image, drafts the newsletter and analyses week-1 results.",
     human="You approve every word before it is public and decide what to change from the numbers.",
     plugins=[("MailPoet", "Plugins > Add Plugin > search 'MailPoet' > Install Now > Activate"),
              ("WooCommerce Analytics", "Built in — Analytics > Coupons / Orders")],
     kit=[("data/brand-brief.txt", "Brand brief"),
          ("data/campaign-brief.txt", "Offer, channels, hashtag, UTM links and KPIs"),
          ("data/campaign-week1.csv", "Mock week-1 results for the AI review"),
          ("templates/social-post-mockup.html", "Open in a browser: load your image, paste your caption, screenshot the post"),
          ("templates/newsletter-resort-linen.html", "Reference newsletter"),
          ("templates/social-posts-reference.txt", "Reference captions"),
          ("assets/images/social-resort-linen-1080.jpg", "Starter post image (1080 × 1080)"),
          ("assets/images/newsletter-header.jpg", "Newsletter header image")],
     flow=[("tag", "RESORT15", "Coupon limited to the four pieces.", "human"),
           ("chat", "AI writes the posts", "Instagram + Facebook, one hashtag.", "ai"),
           ("image", "AI makes the image", "1080 × 1080 post image.", "ai"),
           ("mail", "AI drafts the newsletter", "Into MailPoet, links UTM-tagged.", "ai"),
           ("eyecheck", "You approve", "Nothing goes public without you.", "human"),
           ("chart", "Read the results", "Coupons, orders, source — then decide.", "human")],
     check="Analytics > Coupons shows RESORT15 with your test order, and that order's Order attribution says Source: instagram.",
     steps=[
        dict(title="Create the RESORT15 coupon", where="Marketing > Coupons > Add coupon",
             body="Limit it to the four Resort Linen products and give it a 14-day expiry.",
             value="Code: RESORT15 · Percentage discount · 15 · Coupon expiry date: today + 14 days\nUsage restriction > Products: Resort Linen Camp Shirt, Linen Wide-Leg Trousers, Rattan Crossbody Bag, Linen Summer Shirt\nUsage limits: Usage limit per user 1"),
        dict(title="Write the social posts", where=CHATGPT,
             body="Attach data/brand-brief.txt and data/campaign-brief.txt, then paste the prompt.",
             prompt=("ROLE: You are Harbour & Co's social media lead.\nCONTEXT: Brand brief and campaign brief attached.\n"
                     "TASK: Write (1) an Instagram feed caption, (2) a 3-frame Instagram story script, and (3) a Facebook page post "
                     "for the Resort Linen Drop.\n"
                     "CONSTRAINTS: Lead with the product, not the discount. Mention RESORT15 and the 14-day window once. "
                     "Instagram ≤ 150 words with 5 hashtags including #HarbourResortLinen; Facebook ≤ 90 words with the tracked "
                     "link from the brief. " + RULES + " No urgency tricks such as 'only 2 left'.\n"
                     "FORMAT: Three headed sections."),
             expect="Three on-brand drafts. Compare with templates/social-posts-reference.txt."),
        dict(title="Generate the post image", where="Same ChatGPT chat",
             prompt=("TASK: Create a square 1080 × 1080 Instagram image for the Resort Linen Drop.\n"
                     "CONSTRAINTS: Flat lay on sand linen: a sand linen camp-collar shirt with a sea-glass palm print, wide-leg "
                     "linen trousers and a round rattan bag. Soft daylight. Leave the top third empty for text. Add the words "
                     "'Resort Linen' in a clean sans-serif, Harbour Navy #1B2A41. No other text, no people, no logos."),
             expect="A square image with clear space. If slow, use assets/images/social-resort-linen-1080.jpg."),
        dict(title="Mock up the post for approval", where="templates/social-post-mockup.html (browser)",
             body="Open the mock-up, load your image, paste the Instagram caption. This is what Rachel approves — and what you screenshot for the assessment.",
             expect="An Instagram-style post preview with your image, caption and hashtags."),
        dict(title="Draft the newsletter in MailPoet", where="MailPoet > Emails > Create > Newsletter",
             body="Ask ChatGPT for the copy, pick a simple template, paste the copy and add the header image. Every button links to the newsletter-tagged URL. Use Preview to view it in the browser — do not send to a real list.",
             prompt=("TASK: Write a launch newsletter for the Resort Linen Drop: subject line (≤ 45 characters), preheader "
                     "(≤ 90), a 3-sentence opening, the four products with one line each, the RESORT15 offer and a button "
                     "'Shop Resort Linen'.\nCONSTRAINTS: " + RULES + "\nFORMAT: Subject, preheader, then the body as plain text with [BUTTON] markers."),
             value="Button link: https://YOUR-SITE/product-category/apparel/?utm_source=newsletter&utm_medium=email&utm_campaign=resort-linen"),
        dict(title="Place a test order through the Instagram link", where="Private browser window",
             body="Open the Instagram-tagged link, add the Resort Linen Camp Shirt, apply RESORT15 and check out.",
             value="https://YOUR-SITE/product-category/apparel/?utm_source=instagram&utm_medium=social&utm_campaign=resort-linen",
             expect="RESORT15 takes 15% off the shirt only; the order's Order attribution panel shows Source: instagram."),
        dict(title="Read the campaign numbers", where="Analytics > Coupons · Analytics > Orders",
             body="Set the date range to today. Note orders, net sales and discount for RESORT15. Open the order and check its attribution.",
             expect="RESORT15 listed with 1 order and its discounted amount."),
        dict(title="Ask AI to evaluate week 1", where="Same ChatGPT chat",
             body="Attach data/campaign-week1.csv and paste the prompt.",
             prompt=("ROLE: You are an eCommerce performance analyst.\n"
                     "CONTEXT: The attached CSV is week 1 of the Resort Linen Drop by channel: sessions, orders, revenue, "
                     "RESORT15 uses, refunds, newsletter opens and clicks.\n"
                     "TASK: Pick the THREE metrics that best show whether the campaign works. For each, apply four criteria — "
                     "actionable, comparable over time, attributable to a channel, tied to a decision — and say what the "
                     "number tells us. Then recommend two changes for week 2.\n"
                     "CONSTRAINTS: Use only numbers in the file; show your calculations (conversion rate = orders ÷ sessions).\n"
                     "FORMAT: Table: metric · value · criteria met · meaning. Then two recommendations."),
             expect="A metric review you can defend — check every number against the CSV."),
     ],
     verify=["RESORT15 applies to the four Resort Linen pieces only",
             "Social posts and newsletter were drafted by AI and approved by you",
             "Every campaign link carries utm_source, utm_medium and utm_campaign",
             "The test order shows RESORT15 and Source: instagram",
             "You can name three metrics and the criteria that make each worth tracking"],
     trouble=[("RESORT15 'is not applicable to selected products'", "Add a Resort Linen product to the cart — the coupon is product-restricted."),
              ("Analytics shows nothing", "Analytics refreshes on a schedule. In the Data status box (top right) click Update now, then reload the report."),
              ("Order attribution says 'Direct'", "Open the tagged link in a NEW private window before adding to cart; the source is captured on arrival."),
              ("MailPoet asks to activate a sending service", "You do not need to send — design and use Preview > View in browser.")],
     challenge="Ask ChatGPT to turn the week-1 review into a 5-slide summary for Rachel, with one chart idea per slide.",
     pp=7),
]

# ------------------------------------------------------------------ v16.3: five labs, one per topic
def _dedupe(xs, key):
    seen, out = set(), []
    for x in xs:
        if key(x) not in seen: seen.add(key(x)); out.append(x)
    return out

def _lab(part, num, slug, **kw):
    L = dict(part, num=num, slug=slug, pp=num, parts=[part["num"]], part_titles=[], split=None); L.update(kw); return L

def _merge(a, b, num, slug, **kw):
    L = dict(a, num=num, slug=slug, pp=num, minutes=a["minutes"] + b["minutes"], parts=[a["num"], b["num"]],
             part_titles=[a["title"], b["title"]], split=len(a["steps"]))
    for k in ("deliverables", "plugins", "kit", "steps", "verify", "trouble"):
        L[k] = _dedupe(a[k] + b[k], (lambda x: x[0]) if k in ("plugins", "kit") else repr)
    L.update(kw); return L

_P = {L["num"]: L for L in _PARTS}
LABS = [
    _lab(_P[1], 1, "lab-01-launch-harbour-and-co"),
    _merge(_P[2], _P[3], 2, "lab-02-ai-product-catalogue", icon="layers", short="AI builds the catalogue",
           title="Shoot, Write and Import the New-Season Catalogue with AI",
           hook="ChatGPT shoots the T-shirt photo, writes its copy and turns Rachel's notes into an import-ready CSV. You check every fact.",
           lo="ELO2a, ELO2b · A6, K2, A4, K4",
           deliverables=["The Classic Cotton T-Shirt with an AI photo and fact-checked AI copy: S$29.90, sale S$24.90, SKU, stock, category, alt text",
                         "harbour-co-new-season.csv, generated by AI from the supplier notes and checked by you",
                         "Nine products imported by CSV into Apparel > Shirts / Bottoms / Outerwear and Accessories",
                         "The Premium Polo as a variable product: 3 sizes × 2 colours = 6 priced variations",
                         "Up-sell and cross-sell links on the Classic Cotton T-Shirt"],
           objective=("Edit and curate product web content (A6, K2) and keep the catalogue consistent through bulk updates "
                      "(A4, K4) on the WooCommerce CMS."),
           scenario=("Harbour & Co's best-seller, the Classic Cotton T-Shirt, has no photo and no copy, and the Resort Linen "
                     "pieces arrive next week as scattered WhatsApp notes. A photo shoot costs S$800 and takes a week. In Part A "
                     "ChatGPT shoots and writes the T-shirt and you publish it. In Part B ChatGPT turns Rachel's notes into an "
                     "import-ready CSV; you import it with the core range, build the Premium Polo's variations and link up-sells."),
           ai=("ChatGPT generates the product photo, drafts the descriptions and converts messy notes into a CSV with "
               "WooCommerce's exact column headers."),
           human=("You reject any photo or sentence that breaks the brand brief, and check every SKU, price and stock figure "
                  "before it goes live — the importer will not."),
           flow=[("image", "AI shoots the photo", "A 1:1 flat lay on sand, from the brand rules.", "ai"),
                 ("pen", "AI writes the copy", "Short and long description from the spec only.", "ai"),
                 ("cart", "You publish the T-shirt", "Every field filled; every claim checked.", "human"),
                 ("wand", "AI writes the CSV", "Rachel's notes → WooCommerce headers.", "ai"),
                 ("download", "You check and import", "SKU, price and stock against the notes.", "human"),
                 ("layers", "Variations and up-sells", "Polo Size × Colour; link the next-best item.", "human")],
           check=("All Products lists 11 products with your AI-photographed Classic Cotton T-Shirt among them, the polo shows "
                  "S$39.90 – S$41.90, and Apparel has Shirts, Bottoms and Outerwear under it."),
           challenge=_P[2]["challenge"]),
    _lab(_P[4], 3, "lab-03-ai-policies-payments-shipping"),
    _lab(_P[5], 4, "lab-04-orders-refunds-ai-replies"),
    _merge(_P[6], _P[7], 5, "lab-05-ai-seo-and-campaign", phase=2, icon="megaphone", short="SEO & campaign with AI",
           title="Get Found, Then Launch the Resort Linen Drop — SEO, Social, Results",
           hook="ChatGPT writes the SEO and the campaign; RESORT15 and UTM tags prove which channel sold.",
           lo="ELO5 · A2, K6, K7 (with A3, A4, A6)",
           deliverables=["A keyword map: one primary keyword per page, from AI research checked by you",
                         "Meta titles (≤ 60) and descriptions (≤ 155) on the home page and three products; alt text on every image",
                         "RESORT15: 15% off the four Resort Linen pieces, 14 days, one use per customer",
                         "AI-drafted Instagram and Facebook posts and a MailPoet newsletter, every link UTM-tagged",
                         "A test order through the Instagram link and a one-page results review"],
           objective=("Maintain content that search engines and AI answers can find, then develop and review the metrics that "
                      "show whether the store and its campaign perform (A2, K6, K7)."),
           scenario=("The store works, but nobody can find it — and the Resort Linen Drop goes live today. In Part A ChatGPT "
                     "researches buyer keywords and writes the meta titles, descriptions and alt text you apply in All in One "
                     "SEO. In Part B you create RESORT15, ChatGPT writes the posts, the post image and the newsletter, you tag "
                     "every link, place a test order through the Instagram link and read the results."),
           ai=("ChatGPT researches keywords, writes meta text to the character limits, drafts the posts, image and newsletter, "
               "and analyses the week-1 results."),
           human=("You choose the keyword for each page, approve every word before it is public, and decide what to change "
                  "from the numbers."),
           flow=[("search", "AI finds keywords", "Buyer-intent terms for Singapore.", "ai"),
                 ("pen", "AI writes the meta", "Titles ≤ 60, descriptions ≤ 155, alt text.", "ai"),
                 ("tag", "You create RESORT15", "15% off the four pieces, 14 days.", "human"),
                 ("chat", "AI writes the campaign", "Posts, post image, newsletter — links UTM-tagged.", "ai"),
                 ("eyecheck", "You approve", "Nothing goes public without you.", "human"),
                 ("chart", "Read the results", "The coupon's orders and each order's source.", "human")],
           check=_P[7]["check"], challenge=_P[7]["challenge"]),
]
BY_NUM = {L["num"]: L for L in LABS}
assert [L["num"] for L in LABS] == list(range(1, 6))
assert sum(L["minutes"] for L in LABS) == 90


# ------------------------------------------------------------------ PP v16.3 — five tasks, one per topic, ONE screenshot each from that topic's lab
PP_TASKS = [
    dict(n=1, lab=1, topic=1, codes="A1", title="Launch the storefront",
         task=("Set up WooCommerce for Harbour & Co (setup wizard, Storefront theme, S$ currency, prices inclusive of 9% GST) "
               "and publish an AI-designed homepage as the front page."),
         shot=("ONE screenshot of your store's front page in the browser, showing the AI-designed homepage, the site address of "
               "your demo site, and at least one product price in S$."),
         key=["The front page of the candidate's own demo site (wp1–wp5.tertiarytraining.com) shows a homepage generated with AI "
              "and published as the static front page — not the default Storefront blog or shop.",
              "Branding follows the brief: Harbour & Co name, navy / sea-glass / sand palette or equivalent, collections and "
              "store promises consistent with the brand brief (no unsupported claims).",
              "Prices display in S$ (Singapore dollar currency set), evidencing the store-wide settings."],
         competent="the homepage is live as the front page, follows the brand guidelines and shows S$ pricing (A1)."),
    dict(n=2, lab=2, topic=2, codes="A6, A4", title="Build the catalogue with AI",
         task=("Publish ONE simple product with an AI-generated photo and fact-checked AI descriptions, import at least two "
               "products from a CSV file (you may generate it with AI), create ONE variable product with priced variations, "
               "and organise the products in a category hierarchy."),
         shot=("ONE screenshot of Products > All Products showing your AI-photographed product (with its image thumbnail), the "
               "CSV-imported products, the variable product with its price range, and parent > child categories."),
         key=["All Products list on the candidate's store with the AI-created simple product and its product-photo thumbnail "
              "(not the placeholder), with a price and a real category.",
              "At least two CSV-imported products with SKU, price and stock populated consistently.",
              "A variable product showing a price range (e.g. S$39.90 – S$41.90), evidencing priced variations.",
              "Categories in a hierarchy (e.g. Apparel > Shirts, Apparel > Bottoms)."],
         competent="the catalogue shows a curated AI-created product, bulk-imported products, a priced variable product and a category hierarchy (A6, A4)."),
    dict(n=3, lab=3, topic=3, codes="A3", title="Make checkout keep the store's promises",
         task=("Publish AI-drafted policy pages (privacy, returns, shipping, payment), configure two payment methods and a "
               "Singapore shipping zone with flat rate, free shipping above a minimum order and local pickup."),
         shot=("ONE screenshot of the checkout page showing the shipping options, the payment methods and the privacy / terms "
               "link at checkout."),
         key=["Checkout on the candidate's store lists at least two shipping options from a Singapore zone (flat rate, local pickup; free shipping when the threshold is met).",
              "At least two payment methods with customer-friendly titles (e.g. PayNow or bank transfer, Pay at pickup).",
              "A privacy policy notice and/or terms and conditions link is visible — policy pages are linked to checkout."],
         competent="checkout offers recommended payment and shipping choices that improve the customer experience and links the store's policies (A3)."),
    dict(n=4, lab=4, topic=4, codes="A5", title="Resolve a sales issue",
         task=("Place a test order using a coupon, move it to Completed, refund one item with 'Restock refunded items', and add "
               "an AI-drafted reply as a note to the customer."),
         shot="ONE screenshot of the order's edit page (WooCommerce > Orders) showing the coupon, the refund and the order notes.",
         key=["Order edit screen showing a coupon line (e.g. WELCOME10) and its discount.",
              "A refunded line item and amount, with an order note recording the stock increase (restock).",
              "A note to the customer (purple 'Note to customer' entry) containing the reply."],
         competent="the order evidences the coupon, a restocked refund and a customer reply (A5)."),
    dict(n=5, lab=5, topic=5, codes="A2", title="Measure the campaign",
         task=("Apply AI-written SEO metadata to a product, then run the campaign for it: create a campaign coupon, place a "
               "test order through a UTM-tagged link using the coupon, and review the result in WooCommerce Analytics."),
         shot=("ONE screenshot of Analytics > Coupons (or Analytics > Orders) for the current period showing your campaign "
               "coupon and its order."),
         key=["Analytics report on the candidate's store for the current period listing the campaign coupon (e.g. RESORT15).",
              "Orders count and amount discounted / net sales for that coupon.",
              "Evidence the metric can be attributed to the campaign (coupon and/or the order's attribution source)."],
         competent="the screenshot shows a measurable campaign metric from the store's own analytics (A2)."),
]
assert sorted({c.strip() for t in PP_TASKS for c in t["codes"].split(",")}) == ["A1", "A2", "A3", "A4", "A5", "A6"]
assert [t["lab"] for t in PP_TASKS] == [L["num"] for L in LABS] and [L["topic"] for L in LABS] == [1, 2, 3, 4, 5]
assert all(L["minutes"] == 18 for L in LABS)
