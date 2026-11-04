"""Document Version Control Record rows shared by the Lesson Plan and the Learner Guide."""
import course_data as C

PRIOR = [
 ("14.0", "20 February 2023", "Previous release of 'Building a Successful eCommerce Store with WooCommerce' (under the superseded "
  "course accreditation), one training day with five topics and four in-class activities.", C.TRAINER),
 ("15.0", "10 August 2026", "Major revision under the current course accreditation. Content carried forward from the approved v14 "
  "Master Trainer Slides and re-authored to the current house standard; the four legacy activities expanded into seven structured "
  "hands-on labs; Skills Framework mapping, lab troubleshooting and a WooCommerce glossary added. Assessment stated as Practical "
  "Performance 75 min plus Oral Questioning 15 min.", C.TRAINER),
 ("15.1", "11 August 2026", "Adds the classroom demo lab environment — five demo WordPress training sites (wp1–wp5.tertiarytraining.com), "
  "one per learner, reset before each class — and the Harbour & Co demo-store storyline with named mock products and a sample product CSV.", C.TRAINER),
 ("15.2", "28 September 2026", "Course retitled from 'Building a Successful eCommerce Store with WooCommerce' to 'AI for eCommerce' to "
  "match the current course listing. Topics, labs, schedule and assessment unchanged.", C.TRAINER),
]
V16 = ("16.0", "4 November 2026",
       "Major revision from the trainer-merged v16 master deck. Seven topics: Topic 1 AI for WordPress and WooCommerce (choosing ChatGPT, "
       "Gemini or Claude, model tiers, prompt structure, WordPress 7 AI Connectors and AI features) and Topic 7 SEO in the Age of AI Search "
       "(SEO, AEO, GEO, E-E-A-T, AI for SEO, on-page SEO) join the five WooCommerce topics. The seven labs are rebuilt as one Generative-AI "
       "storyline for Harbour & Co, a Singapore fashion label — set up the store with GenAI (Labs 1–5: AI-designed homepage, AI product photos "
       "and copy, AI-built CSV catalogue, AI-drafted policies with payments and shipping, orders and refunds with AI replies), get found with "
       "SEO (Lab 6) and get customers with digital marketing (Lab 7: social posts, MailPoet newsletter, UTM-tracked RESORT15 campaign). Each lab "
       "has its own folder with an instructions PDF and a Step → Prompt Playbook page, copy-ready prompts, mock data, product images and copy, "
       "WordPress/WooCommerce templates and the Harbour & Co Toolkit plugin; the Markdown lab files are retired. Install-WooCommerce steps and "
       "the new training logins (trainingN@tertiaryinfotech.com) added. Every lab was tested end to end on WordPress 7.1.4 + WooCommerce 11.2.1 "
       "in a docker sandbox (docker/). Deck redesigned in the 'Agentic AI Applications with Claude Code' house design. Schedule re-timed to the "
       "Course Proposal (each LU 60 min classroom + 18 min hands-on). Practical Performance updated to v16.1: eight screenshot tasks, one per lab "
       "outcome; Oral Questioning unchanged.", C.TRAINER)
V161 = ("16.1", "4 November 2026",
        "Topics restructured to the approved Course Proposal (CA-WSQ-2020-002216-v3): five topics, one per Learning Unit, titled as the CP "
        "LUs, each with its CP ELO (ELO1, ELO2a/ELO2b, ELO3, ELO4, ELO5) and the CP topic list as numbered sub-topics (1.2–1.4, 2.1–2.10, "
        "3.1–3.2, 4.1–4.3, 5.1–5.3). The Generative-AI content is kept as added sub-topics: 1.1 Generative AI Tools for WooCommerce, "
        "3.3 Store Policies Drafted with AI, 4.4 Customer Replies Drafted with AI, 5.4 Search Performance (SEO in the Age of AI Search) "
        "and 5.5 Campaign Performance. New sub-topic 2.4 Product Shipping Classes; teaching slides re-ordered into CP order. Learning "
        "outcomes relabelled to the CP ELOs. Labs, schedule minutes and assessment unchanged.", C.TRAINER)
V162 = ("16.2", "4 November 2026",
        "Topics retitled to put AI up front: 1 Overview of AI for eCommerce Store; 2 Manage Products with AI; 3 Manage Payments and "
        "Shipping with AI; 4 Manage Sales with AI; 5 Manage Store Performance with AI. Each topic still maps one-to-one to its Course "
        "Proposal LU, and the learning-unit tables keep the CP LU titles verbatim. Sub-topics, labs, schedule "
        "and assessment unchanged.", C.TRAINER)
V163 = ("16.3", "4 November 2026",
        "Labs streamlined to five, one per topic: Lab 1 Launch Harbour & Co (Topic 1); Lab 2 Shoot, Write and Import the "
        "New-Season Catalogue with AI (Topic 2, former Labs 2 and 3 as Part A and Part B); Lab 3 AI Drafts the Policies (Topic 3); "
        "Lab 4 Run a Day of Orders (Topic 4); Lab 5 Get Found, Then Launch the Resort Linen Drop (Topic 5, former Labs 6 and 7). "
        "Every lab step is kept; each lab runs 18 minutes at the end of its topic. Practical Performance v16.3: five tasks, one "
        "per topic, each ONE screenshot of that topic's lab result, together covering A1–A6. Oral Questioning unchanged.", C.TRAINER)
V164 = (C.VERSION.lstrip("v"), C.VERSION_DATE,
        "Topics retitled to match the published course page: 1 AI-Enabled eCommerce Store Setup and Content Management; "
        "2 AI-Assisted Product Catalogue and Web Content Management; 3 Payment, Shipping and Customer Experience Optimisation; "
        "4 AI-Powered Sales, Order and Promotion Management; 5 eCommerce Analytics and Performance Optimisation. Each topic still "
        "maps one-to-one to its Course Proposal LU (LU titles kept verbatim). Sub-topics, labs, schedule and assessment unchanged; "
        "the Written Assessment (Q&A) paper is retitled AI for eCommerce, and all assessment papers are re-versioned v16.4; questions unchanged.", C.TRAINER)
ROWS = PRIOR + [V16, V161, V162, V163, V164]
