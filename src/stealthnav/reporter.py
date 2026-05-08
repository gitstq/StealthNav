"""
Report generator module.

Generates fingerprint analysis reports in multiple formats:
- JSON (structured data)
- HTML (visual report)
- Markdown (readable report)
- Text (plain text summary)
"""

import hashlib
import json
import os
import time
from typing import Any, Dict, List, Optional

from .collector import FingerprintData
from .scorer import FingerprintScore


class ReportGenerator:
    """Generates fingerprint analysis reports in various formats."""

    RISK_COLORS = {
        "critical": "#e74c3c",
        "high": "#e67e22",
        "medium": "#f1c40f",
        "low": "#2ecc71",
    }

    RISK_EMOJIS = {
        "critical": "🔴",
        "high": "🟠",
        "medium": "🟡",
        "low": "🟢",
    }

    def __init__(self):
        """Initialize the report generator."""
        self._report_id = hashlib.sha256(
            str(time.time()).encode()
        ).hexdigest()[:12]

    def generate_json(
        self,
        fingerprint: FingerprintData,
        score: FingerprintScore,
        output_path: Optional[str] = None,
    ) -> str:
        """
        Generate a JSON report.

        Args:
            fingerprint: Collected fingerprint data.
            score: Calculated score.
            output_path: Optional file path to save the report.

        Returns:
            JSON string of the report.
        """
        report = {
            "report_id": self._report_id,
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "fingerprint": fingerprint.to_dict(),
            "score": score.to_dict(),
        }

        json_str = json.dumps(report, indent=2, ensure_ascii=False)

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(json_str)

        return json_str

    def generate_markdown(
        self,
        fingerprint: FingerprintData,
        score: FingerprintScore,
        output_path: Optional[str] = None,
    ) -> str:
        """
        Generate a Markdown report.

        Args:
            fingerprint: Collected fingerprint data.
            score: Calculated score.
            output_path: Optional file path to save the report.

        Returns:
            Markdown string of the report.
        """
        fp = fingerprint
        lines = [
            f"# 🔍 StealthNav Fingerprint Analysis Report",
            f"",
            f"**Report ID:** `{self._report_id}`  ",
            f"**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}  ",
            f"**Risk Level:** {self.RISK_EMOJIS.get(score.risk_level, '')} **{score.risk_level.upper()}**  ",
            f"**Uniqueness:** {score.uniqueness_percent:.1f}%  ",
            f"**Entropy:** {score.total_entropy_bits:.1f} bits  ",
            f"",
            f"---",
            f"",
            f"## 📊 Summary",
            f"",
            f"{score.summary}",
            f"",
            f"---",
            f"",
            f"## 🖥️ System Information",
            f"",
            f"| Property | Value |",
            f"|----------|-------|",
            f"| OS | {fp.os_info} |",
            f"| Platform | {fp.platform} |",
            f"| CPU Architecture | {fp.cpu_arch} |",
            f"| Python Version | {fp.python_version} |",
            f"| Hostname | {fp.hostname} |",
            f"",
            f"---",
            f"",
            f"## 🌐 Browser Fingerprint Signals",
            f"",
            f"| Signal | Value | Uniqueness | Risk |",
            f"|--------|-------|-----------|------|",
        ]

        for s in score.signal_scores:
            emoji = self.RISK_EMOJIS.get(s.risk_level, "")
            val_display = s.value[:40] + "..." if len(s.value) > 40 else s.value
            lines.append(
                f"| {s.name} | `{val_display}` | {s.uniqueness_percent:.1f}% | {emoji} {s.risk_level} |"
            )

        lines.extend([
            "",
            "---",
            "",
            "## 🛡️ Anti-Detection Recommendations",
            "",
        ])

        for rec in score.recommendations:
            if rec.startswith("CRITICAL"):
                lines.append(f"### 🔴 Critical Actions")
                lines.append(f"> {rec}")
            elif rec.startswith("HIGH"):
                lines.append(f"### 🟠 High Priority")
                lines.append(f"> {rec}")
            elif rec.startswith("Your fingerprint"):
                lines.append(f"### ✅ Status")
                lines.append(f"> {rec}")
            elif rec.startswith("  - "):
                lines.append(f"- {rec[4:]}")
            else:
                lines.append(f"- {rec}")

        lines.extend([
            "",
            "---",
            "",
            "## 📋 Detailed Fingerprint Data",
            "",
            "```json",
            fp.to_json(),
            "```",
            "",
            "---",
            "",
            f"*Generated by [StealthNav](https://github.com/gitstq/StealthNav) v1.0.0*",
        ])

        md_str = "\n".join(lines)

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_str)

        return md_str

    def generate_html(
        self,
        fingerprint: FingerprintData,
        score: FingerprintScore,
        output_path: Optional[str] = None,
    ) -> str:
        """
        Generate an HTML visual report.

        Args:
            fingerprint: Collected fingerprint data.
            score: Calculated score.
            output_path: Optional file path to save the report.

        Returns:
            HTML string of the report.
        """
        risk_color = self.RISK_COLORS.get(score.risk_level, "#95a5a6")
        risk_emoji = self.RISK_EMOJIS.get(score.risk_level, "⚪")

        signal_rows = ""
        for s in score.signal_scores:
            s_color = self.RISK_COLORS.get(s.risk_level, "#95a5a6")
            val_display = s.value[:50] + "..." if len(s.value) > 50 else s.value
            signal_rows += f"""
            <tr>
                <td><strong>{s.name}</strong></td>
                <td><code>{val_display}</code></td>
                <td>{s.entropy_bits:.1f} bits</td>
                <td>{s.uniqueness_percent:.1f}%</td>
                <td>
                    <span style="color:{s_color}; font-weight:bold;">
                        {s.risk_level.upper()}
                    </span>
                </td>
            </tr>"""

        rec_items = ""
        for rec in score.recommendations:
            if rec.startswith("CRITICAL"):
                rec_items += f'<li class="rec-critical">{rec}</li>'
            elif rec.startswith("HIGH"):
                rec_items += f'<li class="rec-high">{rec}</li>'
            else:
                rec_items += f'<li class="rec-info">{rec}</li>'

        fp = fingerprint

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>StealthNav Fingerprint Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #0d1117;
            color: #c9d1d9;
            line-height: 1.6;
            padding: 20px;
        }}
        .container {{ max-width: 1000px; margin: 0 auto; }}
        .header {{
            text-align: center;
            padding: 40px 20px;
            border-bottom: 1px solid #21262d;
            margin-bottom: 30px;
        }}
        .header h1 {{
            font-size: 2em;
            color: #58a6ff;
            margin-bottom: 10px;
        }}
        .header .meta {{
            color: #8b949e;
            font-size: 0.9em;
        }}
        .score-card {{
            background: #161b22;
            border: 1px solid #21262d;
            border-radius: 12px;
            padding: 30px;
            text-align: center;
            margin-bottom: 30px;
        }}
        .score-value {{
            font-size: 3em;
            font-weight: bold;
            color: {risk_color};
        }}
        .score-label {{
            font-size: 1.2em;
            color: #8b949e;
            margin-top: 5px;
        }}
        .risk-badge {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            background: {risk_color}22;
            color: {risk_color};
            font-weight: bold;
            margin-top: 10px;
            border: 1px solid {risk_color}44;
        }}
        .summary {{
            background: #161b22;
            border: 1px solid #21262d;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 30px;
        }}
        .summary h2 {{
            color: #58a6ff;
            margin-bottom: 10px;
        }}
        .section {{
            background: #161b22;
            border: 1px solid #21262d;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 30px;
        }}
        .section h2 {{
            color: #58a6ff;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th, td {{
            padding: 10px 12px;
            text-align: left;
            border-bottom: 1px solid #21262d;
        }}
        th {{
            color: #8b949e;
            font-weight: 600;
            font-size: 0.85em;
            text-transform: uppercase;
        }}
        tr:hover {{ background: #1c2128; }}
        code {{
            background: #1c2128;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.85em;
        }}
        .rec-critical {{
            color: #e74c3c;
            padding: 8px 0;
            border-left: 3px solid #e74c3c;
            padding-left: 12px;
            margin-bottom: 8px;
        }}
        .rec-high {{
            color: #e67e22;
            padding: 8px 0;
            border-left: 3px solid #e67e22;
            padding-left: 12px;
            margin-bottom: 8px;
        }}
        .rec-info {{
            color: #8b949e;
            padding: 6px 0;
            padding-left: 15px;
            margin-bottom: 4px;
        }}
        .footer {{
            text-align: center;
            color: #484f58;
            padding: 20px;
            font-size: 0.85em;
        }}
        .entropy-bar {{
            width: 100%;
            height: 8px;
            background: #21262d;
            border-radius: 4px;
            overflow: hidden;
            margin-top: 10px;
        }}
        .entropy-fill {{
            height: 100%;
            background: {risk_color};
            border-radius: 4px;
            transition: width 0.3s;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 StealthNav Fingerprint Report</h1>
            <div class="meta">
                Report ID: <code>{self._report_id}</code> |
                Generated: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}
            </div>
        </div>

        <div class="score-card">
            <div class="score-value">{score.uniqueness_percent:.1f}%</div>
            <div class="score-label">Fingerprint Uniqueness</div>
            <div class="risk-badge">{risk_emoji} {score.risk_level.upper()}</div>
            <div class="entropy-bar">
                <div class="entropy-fill" style="width: {score.uniqueness_percent}%"></div>
            </div>
            <div style="margin-top: 10px; color: #8b949e;">
                Total Entropy: {score.total_entropy_bits:.1f} bits |
                Signals Analyzed: {len(score.signal_scores)}
            </div>
        </div>

        <div class="summary">
            <h2>📊 Summary</h2>
            <p>{score.summary}</p>
        </div>

        <div class="section">
            <h2>🖥️ System Information</h2>
            <table>
                <tr><td><strong>OS</strong></td><td>{fp.os_info}</td></tr>
                <tr><td><strong>Platform</strong></td><td>{fp.platform}</td></tr>
                <tr><td><strong>CPU Architecture</strong></td><td>{fp.cpu_arch}</td></tr>
                <tr><td><strong>Python Version</strong></td><td>{fp.python_version}</td></tr>
                <tr><td><strong>Hostname</strong></td><td>{fp.hostname}</td></tr>
                <tr><td><strong>Timezone</strong></td><td>{fp.timezone}</td></tr>
                <tr><td><strong>Language</strong></td><td>{fp.language}</td></tr>
                <tr><td><strong>CPU Cores</strong></td><td>{fp.hardware_concurrency}</td></tr>
            </table>
        </div>

        <div class="section">
            <h2>🌐 Fingerprint Signals</h2>
            <table>
                <thead>
                    <tr>
                        <th>Signal</th>
                        <th>Value</th>
                        <th>Entropy</th>
                        <th>Uniqueness</th>
                        <th>Risk</th>
                    </tr>
                </thead>
                <tbody>
                    {signal_rows}
                </tbody>
            </table>
        </div>

        <div class="section">
            <h2>🛡️ Recommendations</h2>
            <ul style="list-style: none;">
                {rec_items}
            </ul>
        </div>

        <div class="footer">
            Generated by StealthNav v1.0.0 | Zero-dependency browser fingerprint analysis
        </div>
    </div>
</body>
</html>"""

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(html)

        return html

    def generate_text(
        self,
        fingerprint: FingerprintData,
        score: FingerprintScore,
        output_path: Optional[str] = None,
    ) -> str:
        """
        Generate a plain text report.

        Args:
            fingerprint: Collected fingerprint data.
            score: Calculated score.
            output_path: Optional file path to save the report.

        Returns:
            Plain text string of the report.
        """
        fp = fingerprint
        lines = [
            "=" * 60,
            "  StealthNav Fingerprint Analysis Report",
            "=" * 60,
            "",
            f"  Report ID:    {self._report_id}",
            f"  Generated:    {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}",
            f"  Risk Level:   {score.risk_level.upper()}",
            f"  Uniqueness:   {score.uniqueness_percent:.1f}%",
            f"  Entropy:      {score.total_entropy_bits:.1f} bits",
            "",
            "-" * 60,
            "  SUMMARY",
            "-" * 60,
            "",
            score.summary,
            "",
            "-" * 60,
            "  SYSTEM INFORMATION",
            "-" * 60,
            "",
            f"  OS:              {fp.os_info}",
            f"  Platform:        {fp.platform}",
            f"  CPU Architecture: {fp.cpu_arch}",
            f"  Python Version:  {fp.python_version}",
            f"  Hostname:        {fp.hostname}",
            f"  Timezone:        {fp.timezone}",
            f"  Language:        {fp.language}",
            f"  CPU Cores:       {fp.hardware_concurrency}",
            "",
            "-" * 60,
            "  FINGERPRINT SIGNALS",
            "-" * 60,
            "",
        ]

        for s in score.signal_scores:
            val_display = s.value[:45] + "..." if len(s.value) > 45 else s.value
            lines.append(f"  {s.name:25s} | {val_display:45s} | {s.uniqueness_percent:5.1f}% | {s.risk_level}")

        lines.extend([
            "",
            "-" * 60,
            "  RECOMMENDATIONS",
            "-" * 60,
            "",
        ])

        for rec in score.recommendations:
            lines.append(f"  {rec}")

        lines.extend([
            "",
            "=" * 60,
            "  Generated by StealthNav v1.0.0",
            "=" * 60,
        ])

        text_str = "\n".join(lines)

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(text_str)

        return text_str
