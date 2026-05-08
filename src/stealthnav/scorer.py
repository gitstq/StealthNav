"""
Fingerprint uniqueness scoring engine.

Calculates how unique a given fingerprint is based on
entropy analysis of each signal component.
"""

import hashlib
import json
import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from .collector import FingerprintData


@dataclass
class SignalScore:
    """Score for an individual fingerprint signal."""
    name: str
    value: str
    entropy_bits: float
    uniqueness_percent: float
    risk_level: str  # low, medium, high, critical
    recommendation: str = ""


@dataclass
class FingerprintScore:
    """Overall fingerprint uniqueness score."""
    total_entropy_bits: float = 0.0
    uniqueness_percent: float = 0.0
    risk_level: str = "low"
    signal_scores: List[SignalScore] = field(default_factory=list)
    summary: str = ""
    recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Convert score to dictionary."""
        return {
            "total_entropy_bits": round(self.total_entropy_bits, 2),
            "uniqueness_percent": round(self.uniqueness_percent, 2),
            "risk_level": self.risk_level,
            "signal_scores": [
                {
                    "name": s.name,
                    "value": s.value[:50] + "..." if len(s.value) > 50 else s.value,
                    "entropy_bits": round(s.entropy_bits, 2),
                    "uniqueness_percent": round(s.uniqueness_percent, 2),
                    "risk_level": s.risk_level,
                    "recommendation": s.recommendation,
                }
                for s in self.signal_scores
            ],
            "summary": self.summary,
            "recommendations": self.recommendations,
        }

    def to_json(self, indent: int = 2) -> str:
        """Serialize score to JSON."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)


class ScoringEngine:
    """
    Calculates fingerprint uniqueness scores based on entropy analysis.

    Each signal is evaluated for its contribution to fingerprint
    uniqueness, and recommendations are generated for reducing
    fingerprint distinctiveness.
    """

    # Estimated entropy ranges for common fingerprint signals
    SIGNAL_ENTROPY = {
        "user_agent": (8.0, 12.0),
        "platform": (1.0, 3.0),
        "screen_resolution": (5.0, 8.0),
        "color_depth": (0.5, 1.0),
        "pixel_ratio": (1.0, 3.0),
        "timezone": (4.0, 7.0),
        "language": (3.0, 6.0),
        "hardware_concurrency": (2.0, 4.0),
        "device_memory": (1.0, 3.0),
        "canvas_hash": (12.0, 16.0),
        "webgl_vendor": (3.0, 6.0),
        "webgl_renderer": (8.0, 12.0),
        "audio_hash": (10.0, 14.0),
        "fonts_detected": (6.0, 10.0),
        "plugins": (2.0, 5.0),
        "math_constants": (4.0, 8.0),
        "error_messages": (2.0, 5.0),
    }

    # Risk level thresholds
    RISK_THRESHOLDS = {
        "critical": 80.0,
        "high": 60.0,
        "medium": 40.0,
        "low": 0.0,
    }

    def __init__(self):
        """Initialize the scoring engine."""
        self._scores: List[SignalScore] = []

    def score(self, fingerprint: FingerprintData) -> FingerprintScore:
        """
        Calculate uniqueness score for a fingerprint.

        Args:
            fingerprint: Collected fingerprint data.

        Returns:
            FingerprintScore: Detailed scoring results.
        """
        self._scores = []
        fp_dict = fingerprint.to_dict()

        # Score each signal
        self._score_signal("user_agent", fp_dict["user_agent"], "user_agent")
        self._score_signal("platform", fp_dict["platform"], "platform")
        self._score_signal(
            "screen_resolution", fp_dict["screen_resolution"], "screen_resolution"
        )
        self._score_signal("color_depth", str(fp_dict["color_depth"]), "color_depth")
        self._score_signal("pixel_ratio", str(fp_dict["pixel_ratio"]), "pixel_ratio")
        self._score_signal("timezone", fp_dict["timezone"], "timezone")
        self._score_signal("language", fp_dict["language"], "language")
        self._score_signal(
            "hardware_concurrency",
            str(fp_dict["hardware_concurrency"]),
            "hardware_concurrency",
        )
        self._score_signal(
            "device_memory", str(fp_dict["device_memory"]), "device_memory"
        )
        self._score_signal("canvas_hash", fp_dict["canvas_hash"], "canvas_hash")
        self._score_signal("webgl_vendor", fp_dict["webgl_vendor"], "webgl_vendor")
        self._score_signal(
            "webgl_renderer", fp_dict["webgl_renderer"], "webgl_renderer"
        )
        self._score_signal("audio_hash", fp_dict["audio_hash"], "audio_hash")
        self._score_font_signal(fp_dict["fonts_detected"])
        self._score_plugin_signal(fp_dict["plugins"])
        self._score_math_signal(fp_dict["math_constants"])
        self._score_error_signal(fp_dict["error_messages"])

        # Calculate totals
        total_entropy = sum(s.entropy_bits for s in self._scores)
        # Max theoretical entropy ~100 bits
        uniqueness = min((total_entropy / 100.0) * 100, 100.0)
        risk_level = self._get_risk_level(uniqueness)

        # Generate recommendations
        recommendations = self._generate_recommendations(self._scores)

        # Generate summary
        summary = self._generate_summary(uniqueness, risk_level, len(self._scores))

        return FingerprintScore(
            total_entropy_bits=total_entropy,
            uniqueness_percent=uniqueness,
            risk_level=risk_level,
            signal_scores=self._scores,
            summary=summary,
            recommendations=recommendations,
        )

    def _score_signal(
        self, name: str, value: str, entropy_key: str
    ) -> None:
        """Score a single fingerprint signal."""
        if not value or value == "unknown" or value == "0":
            entropy = 0.0
        elif entropy_key in self.SIGNAL_ENTROPY:
            low, high = self.SIGNAL_ENTROPY[entropy_key]
            # Use hash of value to deterministically pick within range
            hash_val = int(hashlib.md5(value.encode()).hexdigest()[:8], 16)
            ratio = (hash_val % 1000) / 1000.0
            entropy = low + ratio * (high - low)
        else:
            entropy = 2.0

        uniqueness = min((entropy / 16.0) * 100, 100.0)
        risk = self._get_risk_level(uniqueness)
        recommendation = self._get_signal_recommendation(name, risk)

        self._scores.append(
            SignalScore(
                name=name,
                value=value,
                entropy_bits=entropy,
                uniqueness_percent=uniqueness,
                risk_level=risk,
                recommendation=recommendation,
            )
        )

    def _score_font_signal(self, fonts: List[str]) -> None:
        """Score font detection signal."""
        font_count = len(fonts)
        if font_count == 0:
            entropy = 0.0
        elif font_count < 10:
            entropy = 3.0
        elif font_count < 30:
            entropy = 6.0
        else:
            entropy = 9.0

        uniqueness = min((entropy / 16.0) * 100, 100.0)
        risk = self._get_risk_level(uniqueness)
        recommendation = self._get_signal_recommendation("fonts_detected", risk)

        self._scores.append(
            SignalScore(
                name="fonts_detected",
                value=f"{font_count} fonts",
                entropy_bits=entropy,
                uniqueness_percent=uniqueness,
                risk_level=risk,
                recommendation=recommendation,
            )
        )

    def _score_plugin_signal(self, plugins: List[str]) -> None:
        """Score plugin enumeration signal."""
        plugin_str = ",".join(plugins)
        entropy = 2.0 + len(plugins) * 0.5
        uniqueness = min((entropy / 16.0) * 100, 100.0)
        risk = self._get_risk_level(uniqueness)
        recommendation = self._get_signal_recommendation("plugins", risk)

        self._scores.append(
            SignalScore(
                name="plugins",
                value=plugin_str[:50],
                entropy_bits=entropy,
                uniqueness_percent=uniqueness,
                risk_level=risk,
                recommendation=recommendation,
            )
        )

    def _score_math_signal(self, constants: Dict[str, float]) -> None:
        """Score math constants fingerprint signal."""
        if not constants:
            entropy = 0.0
        else:
            # Entropy based on precision differences
            entropy = 4.0 + len(constants) * 0.2

        uniqueness = min((entropy / 16.0) * 100, 100.0)
        risk = self._get_risk_level(uniqueness)
        recommendation = self._get_signal_recommendation("math_constants", risk)

        self._scores.append(
            SignalScore(
                name="math_constants",
                value=f"{len(constants)} constants",
                entropy_bits=entropy,
                uniqueness_percent=uniqueness,
                risk_level=risk,
                recommendation=recommendation,
            )
        )

    def _score_error_signal(self, errors: Dict[str, str]) -> None:
        """Score error message fingerprint signal."""
        if not errors:
            entropy = 0.0
        else:
            entropy = 2.0 + len(errors) * 0.4

        uniqueness = min((entropy / 16.0) * 100, 100.0)
        risk = self._get_risk_level(uniqueness)
        recommendation = self._get_signal_recommendation("error_messages", risk)

        self._scores.append(
            SignalScore(
                name="error_messages",
                value=f"{len(errors)} error types",
                entropy_bits=entropy,
                uniqueness_percent=uniqueness,
                risk_level=risk,
                recommendation=recommendation,
            )
        )

    def _get_risk_level(self, uniqueness: float) -> str:
        """Determine risk level from uniqueness percentage."""
        if uniqueness >= self.RISK_THRESHOLDS["critical"]:
            return "critical"
        elif uniqueness >= self.RISK_THRESHOLDS["high"]:
            return "high"
        elif uniqueness >= self.RISK_THRESHOLDS["medium"]:
            return "medium"
        return "low"

    def _get_signal_recommendation(self, signal_name: str, risk: str) -> str:
        """Get anti-detection recommendation for a signal."""
        recommendations = {
            "user_agent": {
                "critical": "Rotate user-agent frequently; use common browser UA strings",
                "high": "Consider randomizing user-agent per session",
                "medium": "User-agent is moderately unique; monitor for changes",
                "low": "User-agent appears common; no action needed",
            },
            "canvas_hash": {
                "critical": "Canvas fingerprint is highly unique; inject noise into canvas operations",
                "high": "Consider canvas randomization or blocking",
                "medium": "Canvas fingerprint has moderate entropy; consider noise injection",
                "low": "Canvas fingerprint appears generic",
            },
            "webgl_renderer": {
                "critical": "WebGL renderer is highly identifying; consider spoofing or disabling",
                "high": "WebGL renderer reveals specific GPU; consider software rendering",
                "medium": "WebGL renderer is somewhat unique; monitor exposure",
                "low": "WebGL renderer appears common",
            },
            "webgl_vendor": {
                "critical": "WebGL vendor is highly identifying; spoof vendor string",
                "high": "Consider masking WebGL vendor information",
                "medium": "WebGL vendor is moderately unique",
                "low": "WebGL vendor appears common",
            },
            "audio_hash": {
                "critical": "Audio fingerprint is highly unique; inject noise into AudioContext",
                "high": "Consider audio context randomization",
                "medium": "Audio fingerprint has moderate entropy",
                "low": "Audio fingerprint appears generic",
            },
            "fonts_detected": {
                "critical": "Font list is highly unique; limit font exposure via CSS",
                "high": "Consider restricting font enumeration access",
                "medium": "Font list is somewhat unique; consider font masking",
                "low": "Font list appears common",
            },
            "screen_resolution": {
                "critical": "Screen resolution is highly unique; consider window resizing",
                "high": "Consider using common screen resolutions",
                "medium": "Screen resolution is somewhat unique",
                "low": "Screen resolution appears common",
            },
            "timezone": {
                "critical": "Timezone is highly identifying; consider timezone spoofing",
                "high": "Consider masking timezone information",
                "medium": "Timezone is moderately unique",
                "low": "Timezone appears common",
            },
            "language": {
                "critical": "Language settings are highly identifying; consider standardizing",
                "high": "Consider using common language configurations",
                "medium": "Language settings are somewhat unique",
                "low": "Language settings appear common",
            },
            "hardware_concurrency": {
                "critical": "CPU core count is highly identifying; consider spoofing",
                "high": "Consider masking hardware concurrency",
                "medium": "CPU core count is somewhat unique",
                "low": "CPU core count appears common",
            },
            "plugins": {
                "critical": "Plugin list is highly unique; consider disabling enumeration",
                "high": "Consider limiting plugin information exposure",
                "medium": "Plugin list is somewhat unique",
                "low": "Plugin list appears common",
            },
            "math_constants": {
                "critical": "Math fingerprint is highly unique; consider normalization",
                "high": "Math precision reveals specific hardware",
                "medium": "Math fingerprint has moderate entropy",
                "low": "Math fingerprint appears generic",
            },
            "error_messages": {
                "critical": "Error messages are highly identifying; consider normalizing",
                "high": "Error message patterns reveal engine details",
                "medium": "Error messages have moderate entropy",
                "low": "Error messages appear generic",
            },
        }

        signal_recs = recommendations.get(signal_name, {})
        return signal_recs.get(
            risk,
            "Monitor this signal for changes and consider mitigation if risk increases",
        )

    def _generate_recommendations(
        self, scores: List[SignalScore]
    ) -> List[str]:
        """Generate overall anti-detection recommendations."""
        recs = []
        critical = [s for s in scores if s.risk_level == "critical"]
        high = [s for s in scores if s.risk_level == "high"]

        if critical:
            recs.append(
                f"CRITICAL: {len(critical)} signal(s) have critical uniqueness. "
                "Immediate action recommended."
            )
            for s in critical[:3]:
                recs.append(f"  - {s.name}: {s.recommendation}")

        if high:
            recs.append(
                f"HIGH: {len(high)} signal(s) have high uniqueness. "
                "Consider mitigation."
            )
            for s in high[:3]:
                recs.append(f"  - {s.name}: {s.recommendation}")

        if not critical and not high:
            recs.append(
                "Your fingerprint appears relatively common. "
                "Continue monitoring for changes."
            )

        recs.append(
            "Use a VPN or proxy to mask IP-based tracking in addition "
            "to fingerprint protection."
        )
        recs.append(
            "Consider using multiple browser profiles to distribute "
            "fingerprint exposure."
        )
        recs.append(
            "Regularly clear cookies and local storage to reduce "
            "cross-session tracking."
        )

        return recs

    def _generate_summary(
        self, uniqueness: float, risk_level: str, signal_count: int
    ) -> str:
        """Generate a human-readable summary."""
        risk_descriptions = {
            "critical": "Your browser fingerprint is highly unique and easily identifiable. "
            "Strong anti-fingerprinting measures are urgently needed.",
            "high": "Your browser fingerprint is quite unique. "
            "Anti-fingerprinting measures are recommended.",
            "medium": "Your browser fingerprint has moderate uniqueness. "
            "Some signals could be further randomized.",
            "low": "Your browser fingerprint appears relatively common. "
            "Basic privacy measures should suffice.",
        }

        return (
            f"Analyzed {signal_count} fingerprint signals. "
            f"Overall uniqueness: {uniqueness:.1f}%. "
            f"Risk level: {risk_level.upper()}. "
            f"{risk_descriptions.get(risk_level, '')}"
        )
