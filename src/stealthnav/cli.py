"""
StealthNav CLI - Main entry point.

Lightweight Browser Fingerprint Analysis & Anti-Detection Engine.
Zero external dependencies, pure Python 3.8+.
"""

import argparse
import json
import os
import sys
import time
from typing import List, Optional

# Add src to path for development
src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
if src_path not in sys.path:
    sys.path.insert(0, src_path)

from stealthnav import __version__
from stealthnav.collector import FingerprintCollector, FingerprintData
from stealthnav.scorer import FingerprintScore, ScoringEngine
from stealthnav.reporter import ReportGenerator


def create_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="stealthnav",
        description=(
            "StealthNav - Lightweight Browser Fingerprint Analysis "
            "& Anti-Detection Engine\n\n"
            "Collect browser fingerprint signals, calculate uniqueness "
            "scores, and get anti-detection recommendations."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  stealthnav scan              Scan current environment\n"
            "  stealthnav scan -f json      Export as JSON\n"
            "  stealthnav scan -f html -o report.html\n"
            "  stealthnav scan --quiet      Only show score\n"
            "  stealthnav compare f1.json f2.json  Compare two fingerprints\n"
        ),
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"StealthNav v{__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Scan command
    scan_parser = subparsers.add_parser(
        "scan",
        help="Scan and analyze browser fingerprint",
    )
    scan_parser.add_argument(
        "-f", "--format",
        choices=["text", "json", "markdown", "html"],
        default="text",
        help="Output format (default: text)",
    )
    scan_parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Output file path (default: stdout)",
    )
    scan_parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Only show the score, not the full report",
    )
    scan_parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colored output",
    )

    # Compare command
    compare_parser = subparsers.add_parser(
        "compare",
        help="Compare two fingerprint files",
    )
    compare_parser.add_argument(
        "file1",
        type=str,
        help="First fingerprint JSON file",
    )
    compare_parser.add_argument(
        "file2",
        type=str,
        help="Second fingerprint JSON file",
    )

    # List signals command
    list_parser = subparsers.add_parser(
        "signals",
        help="List all collected fingerprint signals",
    )

    return parser


def print_score_terminal(score: FingerprintScore, use_color: bool = True) -> None:
    """Print a compact score summary to terminal."""
    risk_colors = {
        "critical": "\033[91m",
        "high": "\033[93m",
        "medium": "\033[33m",
        "low": "\033[92m",
    }
    reset = "\033[0m"

    if not use_color:
        risk_colors = {k: "" for k in risk_colors}
        reset = ""

    color = risk_colors.get(score.risk_level, "")
    bar_width = 40
    filled = int(bar_width * score.uniqueness_percent / 100)
    bar = "█" * filled + "░" * (bar_width - filled)

    print(f"\n  {color}{'─' * 50}{reset}")
    print(f"  {color}  StealthNav Fingerprint Score{reset}")
    print(f"  {color}{'─' * 50}{reset}")
    print(f"  Uniqueness:  {score.uniqueness_percent:.1f}%")
    print(f"  Entropy:     {score.total_entropy_bits:.1f} bits")
    print(f"  Risk Level:  {color}{score.risk_level.upper()}{reset}")
    print(f"  [{color}{bar}{reset}]")
    print(f"  {color}{'─' * 50}{reset}\n")

    # Show top risky signals
    high_risk = [
        s for s in score.signal_scores
        if s.risk_level in ("critical", "high")
    ]
    if high_risk:
        print(f"  ⚠️  Top risk signals:")
        for s in high_risk[:5]:
            s_color = risk_colors.get(s.risk_level, "")
            print(
                f"    {s_color}●{reset} {s.name}: "
                f"{s.uniqueness_percent:.1f}% ({s.risk_level})"
            )
        print()


def compare_fingerprints(file1: str, file2: str) -> None:
    """Compare two fingerprint JSON files."""
    try:
        with open(file1, "r", encoding="utf-8") as f:
            fp1 = json.load(f)
        with open(file2, "r", encoding="utf-8") as f:
            fp2 = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error loading files: {e}", file=sys.stderr)
        sys.exit(1)

    print("\n  🔍 Fingerprint Comparison")
    print("  " + "─" * 48)

    fp1_data = fp1.get("fingerprint", fp1)
    fp2_data = fp2.get("fingerprint", fp2)

    signals_to_compare = [
        "user_agent", "platform", "screen_resolution", "timezone",
        "language", "hardware_concurrency", "canvas_hash",
        "webgl_vendor", "webgl_renderer", "audio_hash",
        "os_info", "cpu_arch", "python_version",
    ]

    same_count = 0
    diff_count = 0

    for signal in signals_to_compare:
        v1 = str(fp1_data.get(signal, ""))
        v2 = str(fp2_data.get(signal, ""))
        if v1 == v2:
            status = "✅ SAME"
            same_count += 1
        else:
            status = "❌ DIFF"
            diff_count += 1

        v1_display = v1[:30] + "..." if len(v1) > 30 else v1
        v2_display = v2[:30] + "..." if len(v2) > 30 else v2
        print(f"  {signal:25s} {status}")
        if v1 != v2:
            print(f"    File 1: {v1_display}")
            print(f"    File 2: {v2_display}")

    total = same_count + diff_count
    similarity = (same_count / total * 100) if total > 0 else 0

    print(f"\n  {'─' * 48}")
    print(f"  Similarity: {similarity:.1f}% ({same_count}/{total} signals match)")
    if similarity >= 80:
        print(f"  ⚠️  High similarity - fingerprints may be from same environment")
    elif similarity >= 50:
        print(f"  🔶 Moderate similarity - some signals overlap")
    else:
        print(f"  ✅ Low similarity - fingerprints appear distinct")
    print()


def list_signals() -> None:
    """List all available fingerprint signals."""
    collector = FingerprintCollector()
    fp = collector.collect_all()
    fp_dict = fp.to_dict()

    print("\n  📋 Collected Fingerprint Signals")
    print("  " + "─" * 48)

    for key, value in fp_dict.items():
        if isinstance(value, list):
            display = f"[{len(value)} items]"
        elif isinstance(value, dict):
            display = f"{{{len(value)} entries}}"
        else:
            display = str(value)[:50]
            if len(str(value)) > 50:
                display += "..."

        print(f"  {key:25s} {display}")

    print(f"\n  Total: {len(fp_dict)} signals collected")
    print()


def cmd_scan(args: argparse.Namespace) -> None:
    """Execute the scan command."""
    start_time = time.time()

    # Collect fingerprint
    collector = FingerprintCollector()
    fingerprint = collector.collect_all()

    # Calculate score
    engine = ScoringEngine()
    score = engine.score(fingerprint)

    elapsed = time.time() - start_time

    # Generate report
    generator = ReportGenerator()

    if args.quiet:
        print_score_terminal(score, use_color=not args.no_color)
        return

    if args.format == "json":
        report = generator.generate_json(fingerprint, score, args.output)
    elif args.format == "markdown":
        report = generator.generate_markdown(fingerprint, score, args.output)
    elif args.format == "html":
        report = generator.generate_html(fingerprint, score, args.output)
    else:
        report = generator.generate_text(fingerprint, score, args.output)

    if args.output:
        print(f"\n  ✅ Report saved to: {args.output}")
        print(f"  ⏱️  Analysis completed in {elapsed:.2f}s\n")
    else:
        print(report)
        print(f"\n  ⏱️  Analysis completed in {elapsed:.2f}s")


def main(argv: Optional[List[str]] = None) -> int:
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args(argv)

    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "compare":
        compare_fingerprints(args.file1, args.file2)
    elif args.command == "signals":
        list_signals()
    else:
        parser.print_help()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
