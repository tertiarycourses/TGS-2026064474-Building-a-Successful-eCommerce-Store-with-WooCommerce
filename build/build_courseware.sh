#!/usr/bin/env bash
# Build every artifact for "AI for eCommerce" (TGS-2026064474) from the single source
# (course_data.py + data_labs.py + mock_data.py + lab_kit.py; teaching slides from master_map.json).
#
#   labs/lab-NN-*/  + labs/prompts/   build_labs.py   (instructions PDFs, prompts, data, assets, templates, plugin)
#   PPT + PDF  ->  courseware/        build_slides.py (Claude Code course design, ccdeck.py)
#   LP  + PDF  ->  courseware/        build_lesson_plan.py
#   LG  + PDF  ->  courseware/        build_learner_guide.py (+ LG-*.md at the repo root)
#
# The master deck (build/source/) is only needed to refresh master_map.json: python3 extract_master.py
# Assessment papers, FG and AP are built separately and never committed (see .gitignore).
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; REPO="$(cd "$HERE/.." && pwd)"; OUT="$REPO/courseware"
SOFFICE="${SOFFICE:-soffice}"
cd "$HERE"
echo "==> Labs";          python3 build_labs.py
echo "==> Slides";        python3 build_slides.py
echo "==> Lesson Plan";   python3 build_lesson_plan.py
echo "==> Learner Guide"; python3 build_learner_guide.py
echo "==> PDFs (pass 1)"
"$SOFFICE" --headless --convert-to pdf --outdir "$OUT" "$OUT"/*.pptx "$OUT"/LP-*.docx "$OUT"/LG-*.docx >/dev/null 2>&1
echo "==> Page-numbered TOC"
for doc in "$OUT"/LP-*.docx "$OUT"/LG-*.docx; do pdf="${doc%.docx}.pdf"; [ -f "$pdf" ] && python3 inject_toc.py "$doc" "$pdf"; done
echo "==> PDFs (pass 2)"
"$SOFFICE" --headless --convert-to pdf --outdir "$OUT" "$OUT"/LP-*.docx "$OUT"/LG-*.docx >/dev/null 2>&1
ls -1 "$OUT"
