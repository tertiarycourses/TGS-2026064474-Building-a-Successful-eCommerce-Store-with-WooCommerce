# AI for eCommerce

Set up an online fashion store with Generative AI, get it found in search, and market its launch, in one day.

| Course detail | Information |
|---|---|
| Course code | `TGS-2026064474` |
| Programme | WSQ (SkillsFuture-funded, CASL) |
| Duration | 1 day · 8 hours (6.5 h training + 1.5 h assessment) |
| Registration | **[View course details and register](https://www.tertiarycourses.com.sg/casl-ai-for-ecommerce.html)** |
| Funding | Up to 70% course fee funding for eligible Singapore Citizens and PRs (SkillsFuture, MCES/SME). Eligibility and terms apply; see the [course page](https://www.tertiarycourses.com.sg/casl-ai-for-ecommerce.html). |

![Harbour & Co — the fashion store learners build in this course](assets/screenshots/harbour-home.png)

<sub>Harbour & Co, the Singapore fashion label every lab builds — this store was built from the lab kits on WordPress 7.1.4 + WooCommerce 11.2.1 in the [docker sandbox](docker/).</sub>

## About the course

You run eCommerce for Harbour & Co, a fictional Singapore label making breathable city wear for the tropics. In one day you install WooCommerce and use ChatGPT to design the homepage, shoot and write the products, build the catalogue, draft the store policies, write the SEO and launch a tracked social-and-email campaign, checking every fact before it goes live. For retail and eCommerce staff who run, or are about to run, an online store on WordPress.

## Learning outcomes

Terminal Learning Outcome: Learners will be able to manage WooCommerce content management system.

Enabling Learning Outcomes, as approved in the Course Proposal — one per learning unit:

| ELO | Learning outcome | LU | TSC |
|---|---|---|---|
| ELO1 | Setup and monitor WooCommerce CMS to ensure adherence to guidelines and policies. | LU1 | A1, K1 |
| ELO2a | Edit and curate product website on WooCommerce CMS. | LU2 | A6, K2 |
| ELO2b | Maintain product web content on WooCommerce CMS. | LU2 | A4, K4 |
| ELO3 | Recommend payment and shipping methods on WooCommerce CMS to improve customer experience. | LU3 | A3, K3 |
| ELO4 | Manage issues related to WooCommerce CMS such as sales, out-of-stock, promotion etc. | LU4 | A5, K5 |
| ELO5 | Manage WooCommerce CMS performance. | LU5 | A2, K6, K7 |

## Topics covered

Five topics, one per Course Proposal learning unit (the LU column keeps the CP wording). The sub-topics follow the CP topic list in order; ✦ marks the Generative-AI sub-topics this course adds.

| Topic | Learning unit · ELO | Sub-topics |
|---|---|---|
| 1 · **AI-Enabled eCommerce Store Setup and Content Management** | LU1 Overview of WooCommerce CMS · ELO1 | 1.1 Generative AI Tools for WooCommerce ✦ · 1.2 Setup WooCommerce CMS · 1.3 Configure WooCommerce Themes · 1.4 WooCommerce Settings and Options |
| 2 · **AI-Assisted Product Catalogue and Web Content Management** | LU2 Manage Products on WooCommerce Store · ELO2a, ELO2b | 2.1 Adding and Managing Products · 2.2 Adding Product Images and Galleries · 2.3 Variable Product · 2.4 Product Shipping Classes · 2.5 Managing Product Categories, Tags and Attributes · 2.6 Digital/Downloadable Product Handling · 2.7 Set up Related Products, Up-Sells and Cross-Sells · 2.8 Product CSV Importer and Exporter · 2.9 WooCommerce Customizer · 2.10 WooCommerce Blocks |
| 3 · **Payment, Shipping and Customer Experience Optimisation** | LU3 Manage Payments and Shipping · ELO3 | 3.1 Payment Methods · 3.2 Shipping Options · 3.3 Store Policies Drafted with AI ✦ |
| 4 · **AI-Powered Sales, Order and Promotion Management** | LU4 Manage Sales on WooCommerce Store · ELO4 | 4.1 Manage Orders and Issues · 4.2 Manage Refund · 4.3 Manage Coupon and Promotion · 4.4 Customer Replies Drafted with AI ✦ |
| 5 · **eCommerce Analytics and Performance Optimisation** | LU5 Manage WooCommerce Performance · ELO5 | 5.1 Sales Reports · 5.2 Dashboard Widgets · 5.3 Google Analytics Integration · 5.4 Search Performance: SEO in the Age of AI Search ✦ · 5.5 Campaign Performance: AI Marketing That Measures Itself ✦ |

## Labs

Five labs, one per topic, run as one storyline: set up the store with GenAI (Labs 1–4), then get found and get customers (Lab 5). The last screen of each lab is that topic's Practical Performance screenshot.

| Lab | Topic | Evidence |
|---|---|---|
| [Lab 1 — Launch Harbour & Co — WooCommerce Plus an AI-Designed Homepage](labs/lab-01-launch-harbour-and-co/) | Topic 1 | PP Task 1 |
| [Lab 2 — Shoot, Write and Import the New-Season Catalogue with AI](labs/lab-02-ai-product-catalogue/) | Topic 2 | PP Task 2 |
| [Lab 3 — AI Drafts the Policies, You Switch On Payments and Shipping](labs/lab-03-ai-policies-payments-shipping/) | Topic 3 | PP Task 3 |
| [Lab 4 — Run a Day of Orders — Refund, Restock, Reply with AI](labs/lab-04-orders-refunds-ai-replies/) | Topic 4 | PP Task 4 |
| [Lab 5 — Get Found, Then Launch the Resort Linen Drop — SEO, Social, Results](labs/lab-05-ai-seo-and-campaign/) | Topic 5 | PP Task 5 |

Every lab folder holds:

- `LAB-NN-Instructions.pdf` — steps, values, logins, plugins, and a Prompt Playbook page (step → prompt → step → prompt)
- `COPY-PROMPTS.txt` — every ChatGPT prompt, ready to paste; or open [`labs/prompts/index.html`](labs/prompts/index.html) for copy buttons (works offline)
- `data/` — brand brief and mock data (CSV catalogue, supplier notes, policy facts, customer, campaign results)
- `assets/` — product images and reference product copy
- `templates/` — WordPress and WooCommerce templates: homepage, About Us, policy pages, product description, newsletter, social-post mock-up
- `plugin/` (Lab 1) — the Harbour & Co Toolkit plugin: brand styles, five block patterns, S$ prices, optional block editor for products

## Tools

| Tool | Used for |
|---|---|
| [WordPress](https://wordpress.org) + [WooCommerce](https://woocommerce.com) + Storefront | The store (tested on WordPress 7.1.4, WooCommerce 11.2.1, Storefront 4.6.2) |
| [ChatGPT](https://chatgpt.com) (or Gemini / Claude) | Homepage HTML, product photos and copy, CSV, policies, SEO, posts, newsletter, analysis |
| [All in One SEO](https://wordpress.org/plugins/all-in-one-seo-pack/) | Meta titles, descriptions, focus keyphrase, sitemap (Lab 5) |
| [MailPoet](https://wordpress.org/plugins/mailpoet/) | Campaign newsletter (Lab 5) |
| WooCommerce Analytics + order attribution | Coupon and UTM results (Lab 5) |

Demo training sites — one per learner, reset before every class:

| Site | Login | Username | Password |
|---|---|---|---|
| wp1 | https://wp1.tertiarytraining.com/wp-admin | training1@tertiaryinfotech.com | Tertiary@888 |
| wp2 | https://wp2.tertiarytraining.com/wp-admin | training2@tertiaryinfotech.com | Tertiary@888 |
| wp3 | https://wp3.tertiarytraining.com/wp-admin | training3@tertiaryinfotech.com | Tertiary@888 |
| wp4 | https://wp4.tertiarytraining.com/wp-admin | training4@tertiaryinfotech.com | Tertiary@888 |
| wp5 | https://wp5.tertiarytraining.com/wp-admin | training5@tertiaryinfotech.com | Tertiary@888 |

Rebuild the store at home — [`docker/`](docker/) runs the same stack and seeds the finished Harbour & Co store from the lab kits:

```bash
cd docker
docker compose up -d && bash setup.sh   # WooCommerce, Storefront, Harbour & Co Toolkit, AIOSEO, MailPoet + seed
open http://localhost:8088              # admin: /wp-admin · training1@tertiaryinfotech.com / Tertiary@888
docker compose down -v                  # wipe, like the nightly reset of wp1–wp5
```

The plugin zip is built by `build/build_labs.py` and is not stored in git — zip `labs/lab-01-launch-harbour-and-co/plugin/harbour-co-toolkit/` or use the zip in the LMS Activities folder.

## Repository Structure

```
├── courseware/                 Slide deck (PPT + PDF), Lesson Plan, Learner Guide (DOCX + PDF), archive/
├── labs/
│   ├── lab-01-launch-harbour-and-co/          … lab-05-ai-seo-and-campaign/
│   │   ├── LAB-NN-Instructions.pdf · COPY-PROMPTS.txt
│   │   └── data/ · assets/ · templates/ · plugin/ (Lab 1)
│   └── prompts/index.html      Lab Prompts page (copy buttons, offline)
├── docker/                     WordPress + WooCommerce sandbox: docker-compose.yml, setup.sh, seed/
├── build/                      Single-source builders (deck, LP, LG, labs)
├── assets/                     Logos, screenshots, deck images
└── LG-AI for eCommerce.md      Learner Guide (Markdown mirror)
```

The confidential `assessment/` folder (question papers and answer keys), the Facilitator Guide and the Assessment Plan are not in this repository — they are distributed to trainers through Google Drive and the LMS only.

## Course Details

| | |
|---|---|
| Course title | AI for eCommerce |
| Course code | TGS-2026064474 |
| Skills Framework TSC | Content Management System Utilisation — RET-CIE-4002-1.1 (Retail) |
| Proficiency level | Level 4 |
| Duration | 1 day · 8 hours (9:30 am – 6:30 pm, 1-hour lunch) |
| Assessment | Practical Performance 75 min (five screenshots, one per topic, each from that topic's lab) + Oral Questioning 15 min |
| Mode | Classroom, instructor-led, hands-on |
| Version | Courseware v16.4 · 5 November 2026 |
| Training provider | Tertiary Infotech Academy Pte Ltd (UEN 201200696W) |

Funding — up to 70% for eligible learners (SkillsFuture baseline 50%; MCES and SME up to 70%). Eligibility and terms apply; check the latest fees on the [course page](https://www.tertiarycourses.com.sg/casl-ai-for-ecommerce.html).

## Public package

This repository publishes the current courseware and labs. Superseded versions sit in `courseware/archive/`.

## Building the Courseware

Everything is generated from one source, so the deck, Lesson Plan, Learner Guide and labs cannot drift apart:

```bash
bash build/build_courseware.sh
```

`build/course_data.py` (metadata, topics, schedule) · `build/data_labs.py` (the five labs and their prompts) · `build/mock_data.py` + `build/lab_kit.py` (the Harbour & Co company pack, plugin and templates) · `build/build_slides.py` (deck, Claude Code course design via `ccdeck.py`).

| Artifact | File |
|---|---|
| Trainer slide deck (236 slides) | [courseware/AI for eCommerce-v16.4.pptx](courseware/AI%20for%20eCommerce-v16.4.pptx) · [PDF](courseware/AI%20for%20eCommerce-v16.4.pdf) |
| Lesson Plan | [courseware/LP-AI for eCommerce.docx](courseware/LP-AI%20for%20eCommerce.docx) · [PDF](courseware/LP-AI%20for%20eCommerce.pdf) |
| Learner Guide | [courseware/LG-AI for eCommerce.docx](courseware/LG-AI%20for%20eCommerce.docx) · [PDF](courseware/LG-AI%20for%20eCommerce.pdf) · [Markdown](LG-AI%20for%20eCommerce.md) |

## Contact

- 🌐 Course page: https://www.tertiarycourses.com.sg/casl-ai-for-ecommerce.html
- ✉️ enquiry@tertiaryinfotech.com · ☎️ +65 6100 0613
- 🎓 LMS / TMS: https://lms-tms.tertiaryinfotech.com

---

<div align="center">

[📝 Register for AI for eCommerce →](https://www.tertiarycourses.com.sg/casl-ai-for-ecommerce.html)

<sub>© 2026 Tertiary Infotech Academy Pte Ltd · UEN 201200696W · Harbour & Co is fictional; all store data is synthetic.</sub>

</div>
