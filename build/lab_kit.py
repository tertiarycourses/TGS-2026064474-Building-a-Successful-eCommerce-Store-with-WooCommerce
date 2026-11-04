"""
File contents for the lab kits: the Harbour & Co Toolkit WordPress plugin, the WordPress /
WooCommerce templates (homepage, About, policy pages, product description, newsletter, social
post mock-up), and the CSV / text data sets. build_labs.py writes them into labs/lab-NN-*/.
"""
import csv, io
import course_data as C
import mock_data as M

# ====================================================================== plugin
PLUGIN_PHP = r"""<?php
/**
 * Plugin Name:       Harbour & Co Toolkit
 * Plugin URI:        https://github.com/tertiarycourses/TGS-2026064474-AI-for-eCommerce
 * Description:       Course plugin for AI for eCommerce (TGS-2026064474): Harbour & Co brand styles, storefront block patterns, and an optional block editor for WooCommerce products so the WordPress AI tools work on product pages.
 * Version:           1.0.0
 * Requires at least: 6.5
 * Requires PHP:      7.4
 * Author:            Tertiary Infotech Academy Pte Ltd
 * License:           GPL-2.0-or-later
 * Text Domain:       harbour-co-toolkit
 */

defined( 'ABSPATH' ) || exit;

define( 'HARBOUR_CO_VERSION', '1.0.0' );

/* ------------------------------------------------------------------
 * 1. Brand styles (Lato, Harbour Navy / Sea Glass / Sand / Coral)
 * ------------------------------------------------------------------ */
function harbour_co_styles() {
	wp_enqueue_style( 'harbour-co-lato', 'https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap', array(), null );
	wp_enqueue_style( 'harbour-co', plugins_url( 'assets/harbour-co.css', __FILE__ ), array(), HARBOUR_CO_VERSION );
}
add_action( 'wp_enqueue_scripts', 'harbour_co_styles', 20 );
add_action( 'enqueue_block_editor_assets', 'harbour_co_styles' );

/* ------------------------------------------------------------------
 * 1b. Show Singapore dollars as "S$" (WooCommerce's default SGD symbol is "$")
 * ------------------------------------------------------------------ */
function harbour_co_sgd_symbol( $symbol, $currency ) {
	return 'SGD' === $currency ? 'S&#36;' : $symbol;
}
add_filter( 'woocommerce_currency_symbol', 'harbour_co_sgd_symbol', 10, 2 );

/* ------------------------------------------------------------------
 * 2. Block patterns: + (inserter) > Patterns > Harbour & Co
 * ------------------------------------------------------------------ */
function harbour_co_patterns() {
	if ( ! function_exists( 'register_block_pattern' ) ) {
		return;
	}
	register_block_pattern_category( 'harbour-co', array( 'label' => __( 'Harbour & Co', 'harbour-co-toolkit' ) ) );

	$patterns = array(
		'hero'          => array( 'Hero banner', harbour_co_pattern_hero() ),
		'collections'   => array( 'Three collections', harbour_co_pattern_collections() ),
		'new-arrivals'  => array( 'New arrivals grid', harbour_co_pattern_new_arrivals() ),
		'trust-bar'     => array( 'Trust bar (delivery, returns, payment, pickup)', harbour_co_pattern_trust() ),
		'policy-footer' => array( 'Policy links', harbour_co_pattern_policy_links() ),
	);
	foreach ( $patterns as $slug => $p ) {
		register_block_pattern(
			'harbour-co/' . $slug,
			array(
				'title'      => $p[0],
				'categories' => array( 'harbour-co' ),
				'content'    => $p[1],
			)
		);
	}
}
add_action( 'init', 'harbour_co_patterns' );

function harbour_co_pattern_hero() {
	return '<!-- wp:group {"className":"hc-hero","layout":{"type":"constrained"}} -->
<div class="wp-block-group hc-hero"><!-- wp:paragraph {"className":"hc-kicker"} -->
<p class="hc-kicker">New season · Resort Linen</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">City wear for the tropics</h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Breathable linen and cotton, cut for the walk from the MRT to a cold meeting room.</p>
<!-- /wp:paragraph -->

<!-- wp:buttons -->
<div class="wp-block-buttons"><!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="/shop/">Shop the collection</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons --></div>
<!-- /wp:group -->';
}

function harbour_co_pattern_collections() {
	$cols = array(
		array( 'The Everyday Edit', 'Cotton tees, polos and caps you reach for every morning.' ),
		array( 'Resort Linen', 'European linen shirts and wide-leg trousers for 32°C days.' ),
		array( 'Layers', 'A denim jacket and merino scarf for 20°C offices and long flights.' ),
	);
	$out = '<!-- wp:columns {"className":"hc-collections"} -->
<div class="wp-block-columns hc-collections">';
	foreach ( $cols as $c ) {
		$out .= '<!-- wp:column -->
<div class="wp-block-column"><!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">' . esc_html( $c[0] ) . '</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>' . esc_html( $c[1] ) . '</p>
<!-- /wp:paragraph --></div>
<!-- /wp:column -->';
	}
	return $out . '</div>
<!-- /wp:columns -->';
}

function harbour_co_pattern_new_arrivals() {
	return '<!-- wp:heading {"textAlign":"center","className":"hc-section-title"} -->
<h2 class="wp-block-heading has-text-align-center hc-section-title">New arrivals</h2>
<!-- /wp:heading -->

<!-- wp:shortcode -->
[products limit="8" columns="4" orderby="date" order="DESC"]
<!-- /wp:shortcode -->';
}

function harbour_co_pattern_trust() {
	$items = array(
		array( 'Free delivery', 'on orders from S$100' ),
		array( '14-day returns', 'unworn, with tags' ),
		array( 'PayNow &amp; card', 'or pay at pickup' ),
		array( 'Studio pickup', '71 Ayer Rajah Crescent' ),
	);
	$out = '<!-- wp:columns {"className":"hc-trust"} -->
<div class="wp-block-columns hc-trust">';
	foreach ( $items as $i ) {
		$out .= '<!-- wp:column -->
<div class="wp-block-column"><!-- wp:paragraph -->
<p><strong>' . $i[0] . '</strong><br>' . $i[1] . '</p>
<!-- /wp:paragraph --></div>
<!-- /wp:column -->';
	}
	return $out . '</div>
<!-- /wp:columns -->';
}

function harbour_co_pattern_policy_links() {
	return '<!-- wp:paragraph {"className":"hc-policy-links"} -->
<p class="hc-policy-links"><a href="/shipping-and-delivery/">Shipping &amp; Delivery</a> · <a href="/returns-and-refunds/">Returns &amp; Refunds</a> · <a href="/payment-methods/">Payment Methods</a> · <a href="/privacy-policy/">Privacy Policy</a></p>
<!-- /wp:paragraph -->';
}

/* ------------------------------------------------------------------
 * 3. Optional: block editor for products (Settings > Harbour & Co)
 *    The WordPress AI plugin draws its toolbar in the block editor;
 *    WooCommerce products still default to the classic editor.
 * ------------------------------------------------------------------ */
function harbour_co_block_editor_for_products( $can_edit, $post_type ) {
	if ( 'product' === $post_type && 'yes' === get_option( 'harbour_co_block_editor_products', 'no' ) ) {
		return true;
	}
	return $can_edit;
}
add_filter( 'use_block_editor_for_post_type', 'harbour_co_block_editor_for_products', 10, 2 );

function harbour_co_taxonomies_in_rest( $args ) {
	if ( 'yes' === get_option( 'harbour_co_block_editor_products', 'no' ) ) {
		$args['show_in_rest'] = true;
	}
	return $args;
}
add_filter( 'woocommerce_taxonomy_args_product_cat', 'harbour_co_taxonomies_in_rest' );
add_filter( 'woocommerce_taxonomy_args_product_tag', 'harbour_co_taxonomies_in_rest' );

function harbour_co_settings_page() {
	add_options_page( 'Harbour & Co', 'Harbour & Co', 'manage_options', 'harbour-co', 'harbour_co_render_settings' );
}
add_action( 'admin_menu', 'harbour_co_settings_page' );

function harbour_co_register_setting() {
	register_setting(
		'harbour_co',
		'harbour_co_block_editor_products',
		array(
			'type'              => 'string',
			'default'           => 'no',
			'sanitize_callback' => function ( $v ) {
				return 'yes' === $v ? 'yes' : 'no';
			},
		)
	);
}
add_action( 'admin_init', 'harbour_co_register_setting' );

function harbour_co_render_settings() {
	?>
	<div class="wrap">
		<h1>Harbour &amp; Co Toolkit</h1>
		<p>Brand styles and the <strong>Harbour &amp; Co</strong> block patterns are always on. Find the patterns in any page: <em>+ &gt; Patterns &gt; Harbour &amp; Co</em>.</p>
		<form method="post" action="options.php">
			<?php settings_fields( 'harbour_co' ); ?>
			<label>
				<input type="checkbox" name="harbour_co_block_editor_products" value="yes" <?php checked( get_option( 'harbour_co_block_editor_products', 'no' ), 'yes' ); ?> />
				Use the block editor for WooCommerce products (lets the WordPress AI plugin suggest titles, excerpts and alt text on products)
			</label>
			<?php submit_button(); ?>
		</form>
	</div>
	<?php
}
"""

PLUGIN_CSS = """/* Harbour & Co Toolkit — brand layer over Storefront */
:root { --hc-navy:#1B2A41; --hc-sea:#5FA8A0; --hc-sand:#EFE6D8; --hc-coral:#E4774F; }
body, button, input, select, textarea { font-family: "Lato", "Helvetica Neue", Arial, sans-serif; }
h1, h2, h3, h4, .site-title { font-family: "Lato", "Helvetica Neue", Arial, sans-serif; font-weight: 900; letter-spacing: -0.01em; color: var(--hc-navy); }
.site-header { background: var(--hc-navy) !important; border-bottom: 0; }
.site-header .site-title a, .site-header .site-description,
.site-header .main-navigation ul li a, .site-header .site-header-cart a { color: #fff !important; }
.site-header .site-search { display: none; }
.storefront-primary-navigation { background: var(--hc-navy); }
button, .button, input[type="submit"], .wp-element-button, .wp-block-button__link,
.added_to_cart, .widget a.button { background: var(--hc-coral) !important; border-color: var(--hc-coral) !important; color: #fff !important; border-radius: 6px; }
.button.alt, button.alt, .single_add_to_cart_button { background: var(--hc-navy) !important; border-color: var(--hc-navy) !important; }
.price, .amount { color: var(--hc-navy); font-weight: 700; }
.onsale { background: var(--hc-coral); color: #fff; border: 0; border-radius: 4px; }
.site-footer { background: var(--hc-sand); color: var(--hc-navy); }
.site-footer a { color: var(--hc-navy); }
/* the static front page shows the designed page, not the word "Home" */
.home.page .entry-header, .home.page .storefront-breadcrumb { display: none; }
.home.page .site-content { padding-top: 0; }
/* patterns */
.hc-hero { background: var(--hc-navy); color: #fff; padding: 72px 32px; border-radius: 14px; margin-bottom: 32px; }
.hc-hero h1 { color: #fff; font-size: 3em; margin: 0 0 12px; }
.hc-hero .hc-kicker { color: var(--hc-sea); text-transform: uppercase; letter-spacing: .12em; font-weight: 700; margin: 0 0 8px; }
.hc-collections .wp-block-column { background: #fff; border: 1px solid #E8E0D2; border-radius: 12px; padding: 22px; }
.hc-trust { background: var(--hc-sand); border-radius: 12px; padding: 18px 22px; margin: 32px 0; text-align: center; color: var(--hc-navy); }
.hc-section-title { margin-top: 24px; }
.hc-policy-links { text-align: center; font-size: .95em; }
"""

PLUGIN_README = f"""=== Harbour & Co Toolkit ===
Contributors: tertiaryinfotech
Requires at least: 6.5
Tested up to: {C.STACK['wordpress']}
Requires PHP: 7.4
Stable tag: 1.0.0
License: GPLv2 or later

Course plugin for AI for eCommerce ({C.COURSE_CODE}). Adds the Harbour & Co brand styles, five
block patterns (Hero banner, Three collections, New arrivals grid, Trust bar, Policy links) and an
optional block editor for WooCommerce products (Settings > Harbour & Co). Shows SGD prices as S$.

== Installation ==
Plugins > Add Plugin > Upload Plugin > choose harbour-co-toolkit.zip > Install Now > Activate Plugin.

Tested with WordPress {C.STACK['wordpress']}, WooCommerce {C.STACK['woocommerce']} and Storefront {C.STACK['storefront']}.
"""

# ====================================================================== templates
HOME_HTML = """<!-- Reference answer for Lab 1. Paste everything below into ONE Custom HTML block. -->
<style>
.hc-home{font-family:Lato,"Helvetica Neue",Arial,sans-serif;color:#1B2A41}
.hc-home *{box-sizing:border-box}
.hc-home .hero{background:#1B2A41;color:#fff;border-radius:16px;padding:64px 40px;position:relative;overflow:hidden}
.hc-home .hero:after{content:"";position:absolute;right:-90px;top:-90px;width:320px;height:320px;border-radius:50%;background:#5FA8A0;opacity:.9}
.hc-home .hero:before{content:"";position:absolute;right:120px;bottom:-140px;width:260px;height:260px;border-radius:50%;background:#E4774F;opacity:.85}
.hc-home .kicker{color:#5FA8A0;letter-spacing:.14em;text-transform:uppercase;font-weight:700;font-size:13px;margin:0 0 10px;position:relative;z-index:1}
.hc-home h1{color:#fff;font-size:46px;line-height:1.05;margin:0 0 14px;max-width:560px;position:relative;z-index:1}
.hc-home .hero p{font-size:19px;max-width:520px;margin:0 0 26px;color:#EFE6D8;position:relative;z-index:1}
.hc-home .btn{text-decoration:none!important;display:inline-block;padding:13px 24px;border-radius:8px;font-weight:700;text-decoration:none;margin-right:10px;position:relative;z-index:1}
.hc-home .btn.primary{background:#E4774F;color:#fff}
.hc-home .btn.ghost{border:2px solid #EFE6D8;color:#EFE6D8}
.hc-home .cards{display:flex;gap:18px;margin:34px 0}
.hc-home .card{flex:1;background:#fff;border:1px solid #E8E0D2;border-radius:14px;padding:24px}
.hc-home .card h3{margin:0 0 6px;font-size:21px;color:#1B2A41}
.hc-home .card p{margin:0;color:#555}
.hc-home .card .tag{display:inline-block;font-size:12px;font-weight:700;color:#5FA8A0;letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px}
.hc-home .trust{display:flex;gap:12px;background:#EFE6D8;border-radius:14px;padding:20px;text-align:center}
.hc-home .trust div{flex:1;font-size:15px}
.hc-home .trust b{display:block;font-size:17px}
.hc-home .founder{display:flex;gap:22px;align-items:center;margin:34px 0 10px;padding:24px;border-left:5px solid #E4774F;background:#fff;border-radius:10px}
.hc-home .founder p{margin:0;font-size:17px}
.hc-home .founder small{display:block;margin-top:8px;color:#5FA8A0;font-weight:700}
@media(max-width:700px){.hc-home .cards,.hc-home .trust{flex-direction:column}.hc-home h1{font-size:34px}.hc-home .hero{padding:44px 24px}}
</style>
<div class="hc-home">
  <section class="hero">
    <p class="kicker">New season · Resort Linen</p>
    <h1>City wear for the tropics.</h1>
    <p>Breathable linen and cotton, cut for the walk from the MRT to a 20°C meeting room — and back out into 32°C.</p>
    <a class="btn primary" href="/product-category/apparel/">Shop Resort Linen</a>
    <a class="btn ghost" href="/about-us/">Our story</a>
  </section>
  <div class="cards">
    <div class="card"><span class="tag">All year</span><h3>The Everyday Edit</h3><p>Cotton tees, polos and caps you reach for every morning.</p></div>
    <div class="card"><span class="tag">New</span><h3>Resort Linen</h3><p>150 gsm European linen shirts and wide-leg trousers for hot days.</p></div>
    <div class="card"><span class="tag">For the office</span><h3>Layers</h3><p>A denim jacket and a merino scarf for air-conditioned offices and long flights.</p></div>
  </div>
  <div class="trust">
    <div><b>Free delivery</b>on orders from S$100</div>
    <div><b>14-day returns</b>unworn, with tags</div>
    <div><b>PayNow &amp; card</b>or pay at pickup</div>
    <div><b>Studio pickup</b>71 Ayer Rajah Crescent</div>
  </div>
  <div class="founder">
    <p>"I started Harbour &amp; Co in 2019 because I was tired of choosing between looking sharp and staying cool. Every piece is tested on a real Singapore commute. If it wrinkles badly or traps heat, it does not make the collection."<small>— Rachel Lim, founder</small></p>
  </div>
</div>
"""

ABOUT_HTML = """<!-- Reference About Us page (Lab 1 stretch challenge) — E-E-A-T: real person, first-hand experience, real address. -->
<h2>We make clothes for the Singapore commute</h2>
<p>Harbour &amp; Co started in 2019 in a shared studio at Ayer Rajah. Founder Rachel Lim spent eight years in buying for regional retailers before she set out to solve one problem: clothes that look right in a 20°C office and still breathe at 32°C outside.</p>
<h3>How we choose a fabric</h3>
<ul><li>Every sample is worn on a real commute — MRT, hawker centre, meeting room — before it is approved.</li>
<li>We list fibre, weight in gsm and care on every product page, so you can compare like for like.</li>
<li>If a piece wrinkles badly or traps heat, it does not make the collection.</li></ul>
<h3>Visit the studio</h3>
<p>71 Ayer Rajah Crescent, #02-18, Singapore 139951 · Tuesday to Sunday, 11am–7pm. Try anything on, or collect your online order for free.</p>
<p><em>Questions? Email hello@harbourandco.example — a real person replies within one working day.</em></p>
"""

PRODUCT_DESC_TEMPLATE = """<!-- Long-description structure used in Lab 2. Keep every fact from the product spec. -->
<p><strong>[Hook — 2 sentences: who it is for and the one thing it does best.]</strong></p>
<h3>Fabric &amp; fit</h3>
<ul>
  <li>[Fibre and weight, e.g. 100% combed cotton, 180 gsm]</li>
  <li>[Fit, e.g. relaxed unisex fit — true to size]</li>
  <li>[Finish, e.g. pre-shrunk]</li>
</ul>
<h3>Size guide</h3>
<table>
  <thead><tr><th>Size</th><th>S</th><th>M</th><th>L</th><th>XL</th></tr></thead>
  <tbody><tr><td>Chest width (cm)</td><td>[ ]</td><td>[ ]</td><td>[ ]</td><td>[ ]</td></tr></tbody>
</table>
<h3>Care</h3>
<p>[Care instructions from the spec.]</p>
"""

POLICY_FACTS = f"""HARBOUR & CO — POLICY FACTS (Lab 3) · the only source of numbers for the policy pages
=====================================================================================
Business            Harbour & Co Pte Ltd · UEN 201900000H (training data) · {C.STORE_ADDRESS}
Contact             {C.STORE_EMAIL} · replies within 1 working day
Data Protection Officer  Rachel Lim · dpo@harbourandco.example
Personal data collected  name, email, phone, delivery address, order history; card data is handled by
                    the payment provider and never stored by us
Shared with         payment provider, delivery partner (Ninja Van, training example), email service (MailPoet)
Retention           order records kept 5 years for tax; marketing consent until withdrawn
Customer rights     access and correction requests answered within 30 days; withdraw marketing consent any time

Delivery            Singapore only · flat S$5 · FREE from S$100 (after discounts) · 2–4 working days
                    orders before 2pm (Mon–Fri) leave the same day
Pickup              FREE at the studio, Tue–Sun 11am–7pm; ready in 1 working day; bring the order email
Returns             within 14 days of delivery · unworn, unwashed, tags on · sale items: exchange or store credit
                    faulty items: refund in full, no need to post back if we have a photo
Refunds             to the original payment method within 5–7 working days of approval
Payment             PayNow / bank transfer (order held until payment arrives, cancelled after 3 days)
                    pay at pickup (cash or card at the studio) · cards online (coming soon)
Prices              in S$, inclusive of 9% GST
"""

def _policy(title, sections):
    out = [f"<!-- Reference draft for Lab 3 — {title}. Not legal advice: the owner must review before publishing. -->"]
    for h, body in sections:
        out.append(f"<h2>{h}</h2>")
        out += [f"<p>{b}</p>" if not b.startswith("•") else f"<ul>{''.join(f'<li>{x.strip()}</li>' for x in b.split('•') if x.strip())}</ul>" for b in body]
    return "\n".join(out) + "\n"

POLICIES = {
    "privacy-policy.html": _policy("Privacy Policy", [
        ("Who we are", [f"Harbour &amp; Co Pte Ltd (UEN 201900000H), {C.STORE_ADDRESS}. We follow Singapore's Personal Data Protection Act 2012 (PDPA)."]),
        ("What we collect and why", ["• Name, email, phone and delivery address — to process and deliver your order • Order history — to handle returns and answer questions • Email consent — to send our newsletter, only if you opt in"]),
        ("Who we share it with", ["Only the partners who complete your order: our payment provider, our delivery partner and our email service. Card details go straight to the payment provider; we never see or store them."]),
        ("How long we keep it", ["Order records for 5 years, as tax law requires. Marketing consent until you withdraw it."]),
        ("Your rights", ["You may ask to see or correct the personal data we hold. We reply within 30 days. You can unsubscribe from marketing at any time from any email."]),
        ("Contact our Data Protection Officer", ["Rachel Lim · dpo@harbourandco.example"]),
    ]),
    "returns-and-refunds.html": _policy("Returns & Refunds", [
        ("14-day returns", ["Return any item within 14 days of delivery if it is unworn, unwashed and has its tags on."]),
        ("Sale items", ["Sale items can be exchanged or returned for store credit."]),
        ("Faulty items", ["If something arrives faulty, email a photo to hello@harbourandco.example. We refund in full and you do not need to post it back."]),
        ("Refund timing", ["Refunds go to your original payment method within 5–7 working days of approval."]),
    ]),
    "shipping-and-delivery.html": _policy("Shipping & Delivery", [
        ("Where we deliver", ["Singapore only."]),
        ("Cost", ["• Flat S$5 islandwide • Free delivery on orders from S$100 (after discounts) • Free pickup at our studio"]),
        ("How long", ["2–4 working days. Orders placed before 2pm, Monday to Friday, leave the same day."]),
        ("Studio pickup", [f"{C.STORE_ADDRESS}, Tuesday to Sunday, 11am–7pm. Your order is ready in 1 working day; bring your order email."]),
    ]),
    "payment-methods.html": _policy("Payment Methods", [
        ("PayNow or bank transfer", ["Pay to UEN 201900000H and use your order number as the reference. We hold your order until the payment arrives and cancel unpaid orders after 3 days."]),
        ("Pay at pickup", ["Choose Local pickup at checkout and pay by cash or card at the studio."]),
        ("Cards online", ["Coming soon."]),
        ("Prices", ["All prices are in Singapore dollars and include 9% GST."]),
    ]),
    "terms-and-conditions.html": _policy("Terms and Conditions", [
        ("About these terms", ["These terms apply to orders placed with Harbour &amp; Co Pte Ltd on this website."]),
        ("Orders and prices", ["Prices are in S$ and include 9% GST. An order is accepted when we email your confirmation."]),
        ("Delivery, returns and privacy", ["Our Shipping &amp; Delivery, Returns &amp; Refunds and Privacy Policy pages form part of these terms."]),
        ("Contact", ["hello@harbourandco.example"]),
    ]),
}

CUSTOMER_TWL = f"""MOCK CUSTOMER — Lab 4
=====================
Name      Tan Wei Ling
Email     tan.weiling@example.com
Address   8 Marina Boulevard, #12-04, Singapore 018981
Phone     +65 9000 0000 (training data)

Order     Premium Polo Shirt (M / Black) S$39.90 + Canvas Tote Bag S$24.90
Coupon    WELCOME10 (10% off, min spend S$50)
Delivery  Flat rate S$5.00 · Payment: PayNow or bank transfer

Her email, two days after delivery:
-----------------------------------
Subject: Tote strap came loose

Hi Harbour & Co, I love the polo, thank you! But the stitching on one of the tote bag
straps came undone the first time I carried my laptop in it. Photo attached. Can you
help? I'd rather not travel to Ayer Rajah to return it if possible. — Wei Ling
"""

ORDER_ISSUES = [
    ["issue_id", "customer", "order_items", "status_now", "issue"],
    ["I-01", "Marcus Teo", "Linen Summer Shirt (S$49.90)", "Processing", "Wants size L instead of M before it ships"],
    ["I-02", "Aisha Rahman", "Classic Denim Jacket (S$79.90)", "On hold", "Paid by PayNow 2 days ago, order still on hold"],
    ["I-03", "Jason Lim", "Pleated Midi Skirt (S$46.90)", "Completed", "Skirt is fine but she changed her mind (day 9 after delivery, tags on)"],
    ["I-04", "Priya Nair", "Rattan Crossbody Bag (S$45.90)", "Pending payment", "Placed order 4 days ago, never paid"],
    ["I-05", "Daniel Wong", "Classic Cotton T-Shirt x3", "Processing", "Coupon WELCOME10 rejected; cart was S$74.70"],
]

CUSTOMER_REPLIES = """REFERENCE CUSTOMER REPLIES (Lab 4) — compare with your AI drafts
=====================================================================
1) Faulty item — refund, no return needed
Hi Wei Ling, thank you for the photo, and sorry about the strap. That stitching should not have
given way. We have refunded the Canvas Tote Bag — S$22.41, the price after your WELCOME10 discount —
to your original payment method. It will reach you within 5–7 working days, and there is no need
to send the bag back. Thank you for telling us; we have flagged the batch with our maker.
Harbour & Co Customer Care

2) Out of stock
Hi Marcus, the Linen Summer Shirt in L is out of stock today. We expect more on [date]. Would you
like us to hold your order until then, or refund it now? Either is fine with us.
Harbour & Co Customer Care

3) PayNow received, order moving
Hi Aisha, thank you — your PayNow payment has arrived. Your Classic Denim Jacket is now being
packed and will reach you in 2–4 working days.
Harbour & Co Customer Care
"""

def catalogue_csv(kind=None, images_base=None):
    """WooCommerce importer CSV for products with csv == kind (core / new) or all simple products."""
    rows = [p for p in M.CATALOGUE if (p.get("csv") == kind if kind else p.get("type") != "variable")]
    buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n")
    hdr = ["Type", "SKU", "Name", "Published", "Short description", "Regular price", "Sale price", "Categories",
           "Tags", "In stock?", "Stock", "Weight (kg)"] + (["Images"] if images_base else [])
    w.writerow(hdr)
    for p in rows:
        r = ["simple", p["sku"], p["name"], "1", p["short"], p["regular"], p["sale"], p["cat"], p["tags"], "1",
             p["stock"], p["weight"]]
        if images_base: r.append(f"{images_base}/{p['sku']}.jpg")
        w.writerow(r)
    return buf.getvalue()

def polo_csv():
    buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n")
    w.writerow(["Size", "Colour", "SKU", "Regular price", "Stock"])
    for s, c, sku, price in M.POLO_VARIATIONS: w.writerow([s, c, sku, price, 25])
    return buf.getvalue()

def product_catalogue_csv():
    buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n")
    w.writerow(["SKU", "Name", "Category", "Regular price", "Sale price", "Tags", "Short description"])
    for p in M.CATALOGUE: w.writerow([p["sku"], p["name"], p["cat"], p["regular"], p["sale"], p["tags"], p["short"]])
    return buf.getvalue()

def seo_reference_csv():
    buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n")
    w.writerow(["SKU", "Product", "Focus keyphrase", "Meta title", "Title chars", "Meta description", "Description chars", "Alt text"])
    for p in M.CATALOGUE:
        w.writerow([p["sku"], p["name"], p["keyword"], p["meta_title"], len(p["meta_title"]), p["meta_desc"], len(p["meta_desc"]), p["alt"]])
    return buf.getvalue()

KEYWORD_MAP_TEMPLATE = "Page,Primary keyword,Intent,Meta title (<=60),Meta description (<=155)\nHome,,,,\nResort Linen Camp Shirt,,,,\nLinen Wide-Leg Trousers,,,,\nClassic Cotton T-Shirt,,,,\n"

CAMPAIGN_WEEK1 = [
    ["channel", "sessions", "orders", "revenue_sgd", "resort15_uses", "refunds", "newsletter_sent", "newsletter_opens", "newsletter_clicks"],
    ["instagram", "1840", "37", "2386.50", "31", "1", "", "", ""],
    ["facebook", "620", "9", "571.40", "7", "0", "", "", ""],
    ["newsletter", "410", "18", "1268.80", "16", "2", "2400", "1032", "410"],
    ["organic_search", "980", "14", "806.10", "2", "0", "", "", ""],
    ["direct", "760", "11", "590.20", "1", "1", "", "", ""],
]

SOCIAL_REFERENCE = f"""REFERENCE SOCIAL POSTS — {C.CAMPAIGN['name']} (Lab 5)
=================================================
INSTAGRAM FEED
Linen that breathes at 32°C and still looks sharp at 20°C.
The Resort Linen Drop is here: a camp-collar shirt in 150 gsm European linen with our sea-glass palm
print, high-rise wide-leg trousers, and a hand-woven rattan crossbody bag.
Use RESORT15 for 15% off the Resort Linen pieces for the next 14 days.
Shop via the link in bio — or try them on at our Ayer Rajah studio, Tue–Sun.
#HarbourResortLinen #SingaporeFashion #LinenShirt #CityWear #MadeForTheTropics

INSTAGRAM STORY (3 frames)
1  "Too hot outside, too cold inside?"  (shirt close-up)
2  "Resort Linen: 150 gsm European linen."  (flat lay of the four pieces)
3  "RESORT15 · 15% off · 14 days"  + link sticker → tracked link

FACEBOOK
New season, new linen. Our Resort Linen Drop brings a palm-print camp shirt, wide-leg linen trousers
and a rattan bag made for Singapore days. RESORT15 takes 15% off the four pieces for 14 days.
Free delivery from S$100. https://YOUR-SITE/product-category/apparel/?{C.CAMPAIGN['utm'].replace('instagram', 'facebook')}
"""

NEWSLETTER_HTML = f"""<!-- Reference newsletter for Lab 5 (MailPoet). Subject: New: linen made for 32°C · Preheader: The Resort Linen Drop is here — 15% off for 14 days with RESORT15 -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EFE6D8;font-family:Lato,Arial,sans-serif;color:#1B2A41">
<tr><td align="center" style="padding:24px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:12px;overflow:hidden">
<tr><td><img src="newsletter-header.jpg" width="600" alt="Resort Linen — breathable city wear for the tropics" style="display:block;width:100%"></td></tr>
<tr><td style="padding:28px 32px">
<h1 style="margin:0 0 12px;font-size:26px">The Resort Linen Drop is here</h1>
<p style="font-size:16px;line-height:1.5">Hot outside, cold inside — you know the Singapore commute. Our new linen pieces are cut for both. Here is what landed this week:</p>
<ul style="font-size:16px;line-height:1.6">
<li><b>Resort Linen Camp Shirt</b> — 150 gsm European linen, sea-glass palm print · S$59.90</li>
<li><b>Linen Wide-Leg Trousers</b> — high rise, elastic back, deep pockets · S$69.90</li>
<li><b>Rattan Crossbody Bag</b> — hand-woven, leather strap · S$45.90</li>
<li><b>Linen Summer Shirt</b> — washed linen, regular fit · S$49.90</li>
</ul>
<p style="font-size:16px">Use <b>RESORT15</b> for 15% off these four pieces for the next 14 days.</p>
<p style="text-align:center;margin:26px 0"><a href="https://YOUR-SITE/product-category/apparel/?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=resort-linen" style="background:#E4774F;color:#ffffff;padding:14px 28px;border-radius:8px;text-decoration:none;font-weight:700">Shop Resort Linen</a></p>
<p style="font-size:13px;color:#6b6862">Free delivery from S$100 · 14-day returns · Studio pickup at 71 Ayer Rajah Crescent</p>
</td></tr></table></td></tr></table>
"""

SOCIAL_MOCKUP_HTML = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Social post mock-up — Harbour & Co</title>
<style>
body{margin:0;background:#EFE6D8;font-family:-apple-system,"Segoe UI",Roboto,Arial,sans-serif;display:flex;flex-direction:column;align-items:center;padding:24px}
.tools{max-width:470px;width:100%;margin-bottom:14px;color:#1B2A41;font-size:14px}
.tools label{display:block;margin:6px 0}
.post{background:#fff;width:470px;border:1px solid #dbdbdb;border-radius:8px;overflow:hidden}
.head{display:flex;align-items:center;gap:10px;padding:12px}
.avatar{width:34px;height:34px;border-radius:50%;background:#1B2A41;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:13px}
.name{font-weight:600;font-size:14px}.sub{font-size:12px;color:#8e8e8e}
.img{width:470px;height:470px;background:#f2f2f2 center/cover no-repeat;display:flex;align-items:center;justify-content:center;color:#999}
.icons{padding:10px 12px 4px;font-size:22px;letter-spacing:10px}
.likes{padding:0 12px;font-weight:600;font-size:14px}
.cap{padding:6px 12px 14px;font-size:14px;line-height:1.45;white-space:pre-wrap;outline:none}
.cap b{font-weight:600}
</style></head><body>
<div class="tools">
<b>Lab 5 — load your AI image, then click the caption to paste yours.</b> Screenshot the white post for your campaign review.
<label>Image: <input type="file" id="f" accept="image/*"></label>
</div>
<div class="post">
<div class="head"><div class="avatar">H&amp;C</div><div><div class="name">harbourandco.sg</div><div class="sub">Singapore · Sponsored</div></div></div>
<div class="img" id="img">your 1080 × 1080 image</div>
<div class="icons">♡ 💬 ➤</div>
<div class="likes">1,024 likes</div>
<div class="cap" contenteditable="true"><b>harbourandco.sg</b> Paste your AI-written caption here…
#HarbourResortLinen</div>
</div>
<script>
document.getElementById('f').addEventListener('change',function(e){var r=new FileReader();r.onload=function(){var d=document.getElementById('img');d.style.backgroundImage='url('+r.result+')';d.textContent=''};r.readAsDataURL(e.target.files[0])});
</script></body></html>
"""

def product_spec(p):
    sizes = "S 50 · M 53 · L 56 · XL 59" if p["art"] in ("tee", "polo", "shirt", "resort") else "n/a"
    return (f"PRODUCT SPEC — {p['name']} ({p['sku']})\n" + "=" * 60 + "\n"
            f"Price        S${p['regular']}" + (f" · launch sale S${p['sale']}" if p["sale"] else "") + " (incl. 9% GST)\n"
            f"Category     {p['cat']}\nTags         {p['tags']}\nStock        {p['stock']} units\nWeight       {p['weight']} kg\n"
            f"Fabric       {p['fabric']}\nFit          {p['fit']}\nCare         {p['care']}\n"
            f"Chest width  {sizes} (cm, garment laid flat)\n"
            "Do not claim cooling, anti-sweat or sustainability benefits — we have no test data for them.\n")

def description_txt(p):
    return (f"{p['name']} ({p['sku']}) — reference AI output\n" + "=" * 60 + "\n\nSHORT DESCRIPTION\n" + p["short"] + "\n\nLONG DESCRIPTION\n"
            + "\n\n".join(p["long"]) + f"\n\nFabric & fit: {p['fabric']} · {p['fit']}\nCare: {p['care']}\n\n"
            f"SEO\nFocus keyphrase: {p['keyword']}\nMeta title ({len(p['meta_title'])}): {p['meta_title']}\n"
            f"Meta description ({len(p['meta_desc'])}): {p['meta_desc']}\nAlt text: {p['alt']}\n")
