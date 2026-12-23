"""
Local Pre-Publish Anti-Slop Checker for YouTube Brain.

Imports the exact detector modules directly from:
  I:\\Youtube Work\\AI slop detection\\slop-detector-console
so we can audit unpublished local scripts, title batches, and thumbnail folders
BEFORE a single video is uploaded to YouTube!

Usage examples:
  python check_local_scripts.py --scripts-dir "I:\\Youtube Work\\Boring history\\scripts"
  python check_local_scripts.py --titles-file "titles.txt"
  python check_local_scripts.py --thumbs-dir "I:\\Youtube Work\\Boring history\\thumbnails"
  python check_local_scripts.py --scripts-dir "..." --titles-file "..." --thumbs-dir "..."
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

SLOP_CONSOLE_ROOT = pathlib.Path(r"I:\Youtube Work\AI slop detection\slop-detector-console")
if not SLOP_CONSOLE_ROOT.exists():
    print(f"[error] Slop detector console not found at: {SLOP_CONSOLE_ROOT}")
    sys.exit(1)

sys.path.insert(0, str(SLOP_CONSOLE_ROOT))

from core.detectors.script_structure import analyze_script_structure  # noqa: E402
from core.detectors.title_patterns import analyze_title_patterns  # noqa: E402
from core.detectors.visual_templates import analyze_visual_templates  # noqa: E402

SCRIPT_EXTS = {".txt", ".md", ".srt", ".vtt"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _grade(score: float, green_max: float, yellow_max: float) -> str:
    if score < green_max:
        return "GREEN (SAFE)"
    if score < yellow_max:
        return "YELLOW (AT RISK)"
    return "RED (SLOP RISK)"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pre-publish local anti-slop audit using slop-detector-console detectors"
    )
    parser.add_argument("--scripts-dir", type=str, default="", help="Folder of local script files (.txt/.md/.srt/.vtt)")
    parser.add_argument("--titles-file", type=str, default="", help="Text file with one video title per line")
    parser.add_argument("--thumbs-dir", type=str, default="", help="Folder of local thumbnail images (.png/.jpg/.webp)")
    parser.add_argument("--json-out", type=str, default="", help="Optional path to save full JSON report")
    args = parser.parse_args()

    if not (args.scripts_dir or args.titles_file or args.thumbs_dir):
        parser.print_help()
        return 1

    report: dict[str, Any] = {}

    if args.titles_file:
        tpath = pathlib.Path(args.titles_file)
        lines = [ln.strip() for ln in tpath.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
        videos = [{"video_id": f"t_{i+1}", "title": t} for i, t in enumerate(lines)]
        res = analyze_title_patterns(videos)
        report["titles"] = res
        print("\n=== TITLE FORMULA CHECK (Target: < 0.25) ===")
        print(f"Checked: {res['total_checked']} titles | Score: {res['score']:.3f} -> {_grade(res['score'], 0.25, 0.45)}")
        print(f"Dominant skeleton ({res['dominant_count']}/{res['total_checked']}): {res['dominant_pattern']}")
        if res.get("finding"):
            print(f"Finding: {res['finding']}")

    if args.scripts_dir:
        sdir = pathlib.Path(args.scripts_dir)
        files = sorted(p for p in sdir.rglob("*") if p.is_file() and p.suffix.lower() in SCRIPT_EXTS)
        videos = [
            {
                "video_id": f"s_{i+1}",
                "title": p.stem,
                "transcript": p.read_text(encoding="utf-8", errors="ignore"),
            }
            for i, p in enumerate(files)
        ]
        res = analyze_script_structure(videos)
        report["scripts"] = res
        print("\n=== SCRIPT STRUCTURE & AI-CLICHE CHECK (Target: < 0.25) ===")
        print(f"Checked: {res['sampled_count']} scripts | Score: {res['score']:.3f} -> {_grade(res['score'], 0.25, 0.45)}")
        print(
            f"Hook overlap: {round(res['hook_overlap']*100)}% | Outro overlap: {round(res['outro_overlap']*100)}% | "
            f"5-gram overlap: {round(res['long_phrase_overlap']*100)}% | Burstiness CV: {res['avg_burstiness']:.2f}"
        )
        print(f"AI marker density: {round(res['ai_marker_density']*100)}% | Matched clichés: {res.get('matched_ai_markers', [])}")
        print(f"Repeated 5-grams: {res.get('repeated_phrases', [])}")
        print(f"Profanity: {res['profanity_summary']} | Mature topic hits: {res['mature_topic_hits']}")
        if res.get("finding"):
            print(f"Finding: {res['finding']}")

    if args.thumbs_dir:
        idir = pathlib.Path(args.thumbs_dir)
        files = sorted(p for p in idir.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
        videos = [
            {
                "video_id": f"v_{i+1}",
                "title": p.name,
                "thumbnail_local_path": str(p),
            }
            for i, p in enumerate(files)
        ]
        res = analyze_visual_templates(videos)
        report["thumbnails"] = res
        print("\n=== THUMBNAIL VISUAL TEMPLATE CHECK (Target: < 0.30) ===")
        print(f"Checked: {res['analyzed_count']} thumbnails | Score: {res['score']:.3f} -> {_grade(res['score'], 0.30, 0.55)}")
        print(
            f"Primary cluster: {res['dominant_cluster_count']}/{res['analyzed_count']} | "
            f"Mean layout match: {round(res['mean_layout_similarity']*100)}% | "
            f"Mean combined sim: {round(res['mean_similarity']*100)}%"
        )
        if res.get("top_pairs"):
            print("Most similar thumbnail pairs:")
            for pair in res["top_pairs"][:3]:
                print(f"  - {pair['similarity']:.3f}: {pair['video_a']} <-> {pair['video_b']}")
        if res.get("finding"):
            print(f"Finding: {res['finding']}")

    if args.json_out:
        out_path = pathlib.Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nSaved JSON report: {out_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
