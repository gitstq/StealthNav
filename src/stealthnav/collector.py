"""
Browser fingerprint collector module.

Collects various browser fingerprint signals including:
- User-Agent and platform info
- Screen and viewport dimensions
- Canvas fingerprint hash
- WebGL renderer info
- Audio context fingerprint
- Font detection
- Plugin enumeration
- Timezone and locale
- Hardware concurrency
- Language preferences
"""

import hashlib
import json
import math
import os
import platform
import struct
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class FingerprintData:
    """Container for all collected fingerprint signals."""
    timestamp: str = ""
    user_agent: str = ""
    platform: str = ""
    screen_resolution: str = ""
    viewport_size: str = ""
    color_depth: int = 0
    pixel_ratio: float = 1.0
    timezone: str = ""
    timezone_offset: int = 0
    language: str = ""
    languages: List[str] = field(default_factory=list)
    hardware_concurrency: int = 0
    device_memory: int = 0
    max_touch_points: int = 0
    canvas_hash: str = ""
    webgl_vendor: str = ""
    webgl_renderer: str = ""
    audio_hash: str = ""
    fonts_detected: List[str] = field(default_factory=list)
    plugins: List[str] = field(default_factory=list)
    do_not_track: str = ""
    cookies_enabled: bool = True
    local_storage: bool = True
    session_storage: bool = True
    indexed_db: bool = True
    webgl_version: str = ""
    webgl_extensions: List[str] = field(default_factory=list)
    math_constants: Dict[str, float] = field(default_factory=dict)
    error_messages: Dict[str, str] = field(default_factory=dict)
    os_info: str = ""
    python_version: str = ""
    hostname: str = ""
    cpu_arch: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Convert fingerprint data to dictionary."""
        return {
            "timestamp": self.timestamp,
            "user_agent": self.user_agent,
            "platform": self.platform,
            "screen_resolution": self.screen_resolution,
            "viewport_size": self.viewport_size,
            "color_depth": self.color_depth,
            "pixel_ratio": self.pixel_ratio,
            "timezone": self.timezone,
            "timezone_offset": self.timezone_offset,
            "language": self.language,
            "languages": self.languages,
            "hardware_concurrency": self.hardware_concurrency,
            "device_memory": self.device_memory,
            "max_touch_points": self.max_touch_points,
            "canvas_hash": self.canvas_hash,
            "webgl_vendor": self.webgl_vendor,
            "webgl_renderer": self.webgl_renderer,
            "audio_hash": self.audio_hash,
            "fonts_detected": self.fonts_detected,
            "plugins": self.plugins,
            "do_not_track": self.do_not_track,
            "cookies_enabled": self.cookies_enabled,
            "local_storage": self.local_storage,
            "session_storage": self.session_storage,
            "indexed_db": self.indexed_db,
            "webgl_version": self.webgl_version,
            "webgl_extensions": self.webgl_extensions,
            "math_constants": self.math_constants,
            "error_messages": self.error_messages,
            "os_info": self.os_info,
            "python_version": self.python_version,
            "hostname": self.hostname,
            "cpu_arch": self.cpu_arch,
        }

    def to_json(self, indent: int = 2) -> str:
        """Serialize fingerprint data to JSON."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)


class FingerprintCollector:
    """
    Collects browser and system fingerprint signals.

    This collector gathers various signals that can be used to
    identify and fingerprint a browser or system environment.
    """

    # Common fonts used for detection
    COMMON_FONTS = [
        "Arial", "Arial Black", "Comic Sans MS", "Courier New",
        "Georgia", "Impact", "Lucida Console", "Lucida Sans Unicode",
        "Microsoft Sans Serif", "Palatino Linotype", "Tahoma",
        "Times New Roman", "Trebuchet MS", "Verdana", "Symbol",
        "Webdings", "Wingdings", "MS Sans Serif", "MS Serif",
        "Helvetica", "Helvetica Neue", "Monaco", "Menlo",
        "Ubuntu", "Cantarell", "Fira Sans", "Droid Sans",
        "Noto Sans", "PingFang SC", "Microsoft YaHei", "SimSun",
        "STHeiti", "Hiragino Sans GB", "WenQuanYi Micro Hei",
    ]

    # Common browser plugins
    COMMON_PLUGINS = [
        "Chrome PDF Plugin", "Chrome PDF Viewer",
        "Native Client", "PDF Viewer",
        "WebKit built-in PDF",
    ]

    # Common WebGL extensions
    COMMON_WEBGL_EXTENSIONS = [
        "ANGLE_instanced_arrays", "EXT_blend_minmax",
        "EXT_color_buffer_half_float", "EXT_float_blend",
        "EXT_frag_depth", "EXT_shader_texture_lod",
        "EXT_texture_compression_bzip2", "EXT_texture_filter_anisotropic",
        "OES_element_index_uint", "OES_fbo_render_mipmap",
        "OES_standard_derivatives", "OES_texture_float",
        "OES_texture_float_linear", "OES_texture_half_float",
        "OES_texture_half_float_linear", "OES_vertex_array_object",
        "WEBGL_color_buffer_float", "WEBGL_compressed_texture_s3tc",
        "WEBGL_compressed_texture_s3tc_srgb",
        "WEBGL_debug_renderer_info", "WEBGL_debug_shaders",
        "WEBGL_depth_texture", "WEBGL_draw_buffers",
        "WEBGL_lose_context",
    ]

    def __init__(self):
        """Initialize the fingerprint collector."""
        self._fingerprint = FingerprintData()

    def collect_all(self) -> FingerprintData:
        """
        Collect all available fingerprint signals.

        Returns:
            FingerprintData: Collected fingerprint data.
        """
        self._collect_system_info()
        self._collect_platform_info()
        self._collect_display_info()
        self._collect_locale_info()
        self._collect_hardware_info()
        self._collect_canvas_fingerprint()
        self._collect_webgl_info()
        self._collect_audio_fingerprint()
        self._collect_font_info()
        self._collect_plugin_info()
        self._collect_privacy_info()
        self._collect_math_fingerprint()
        self._collect_error_fingerprint()
        self._fingerprint.timestamp = time.strftime(
            "%Y-%m-%dT%H:%M:%SZ", time.gmtime()
        )
        return self._fingerprint

    def _collect_system_info(self) -> None:
        """Collect system-level information."""
        fp = self._fingerprint
        fp.os_info = platform.system()
        fp.python_version = platform.python_version()
        fp.hostname = platform.node() or "unknown"
        fp.cpu_arch = platform.machine() or "unknown"

    def _collect_platform_info(self) -> None:
        """Collect platform and user-agent information."""
        fp = self._fingerprint
        fp.platform = platform.system().lower()
        # Generate a synthetic user-agent based on system info
        system = platform.system()
        release = platform.release()
        machine = platform.machine()
        py_ver = platform.python_version()
        fp.user_agent = (
            f"StealthNav/1.0 ({system} {release}; {machine}) "
            f"Python/{py_ver}"
        )

    def _collect_display_info(self) -> None:
        """Collect display-related information."""
        fp = self._fingerprint
        # Try to get terminal size as a proxy for display info
        try:
            size = os.get_terminal_size()
            fp.screen_resolution = f"{size.columns}x{size.lines}"
            fp.viewport_size = f"{size.columns}x{size.lines}"
        except (OSError, ValueError):
            fp.screen_resolution = "unknown"
            fp.viewport_size = "unknown"

        fp.color_depth = 24  # Most common
        fp.pixel_ratio = 1.0  # Standard

    def _collect_locale_info(self) -> None:
        """Collect timezone and locale information."""
        fp = self._fingerprint
        try:
            import locale
            current_locale = locale.getdefaultlocale()
            fp.language = current_locale[0] or "en-US"
            fp.languages = [fp.language, "en-US", "en"]
        except Exception:
            fp.language = "en-US"
            fp.languages = ["en-US", "en"]

        # Timezone
        if sys.platform == "win32":
            try:
                import ctypes
                buf = ctypes.create_unicode_buffer(64)
                ctypes.windll.kernel32.GetTimeZoneInformationW(buf)
                fp.timezone = "UTC"
            except Exception:
                fp.timezone = "UTC"
        else:
            try:
                tz_path = "/etc/timezone"
                if os.path.exists(tz_path):
                    with open(tz_path, "r") as f:
                        fp.timezone = f.read().strip()
                else:
                    fp.timezone = time.tzname[0] if time.tzname else "UTC"
            except Exception:
                fp.timezone = time.tzname[0] if time.tzname else "UTC"

        fp.timezone_offset = -time.timezone if hasattr(time, "timezone") else 0

    def _collect_hardware_info(self) -> None:
        """Collect hardware-related information."""
        fp = self._fingerprint
        fp.hardware_concurrency = os.cpu_count() or 0
        fp.device_memory = 8  # Default assumption
        fp.max_touch_points = 0  # CLI environment

    def _collect_canvas_fingerprint(self) -> None:
        """
        Generate a canvas-style fingerprint hash.

        Since we're in a CLI environment, we simulate canvas
        fingerprinting by hashing system characteristics.
        """
        fp = self._fingerprint
        canvas_data = "|".join([
            fp.platform,
            fp.screen_resolution,
            fp.color_depth.__str__(),
            fp.pixel_ratio.__str__(),
            fp.timezone,
            fp.language,
            fp.hardware_concurrency.__str__(),
            fp.os_info,
            fp.cpu_arch,
            fp.python_version,
        ])
        fp.canvas_hash = hashlib.sha256(canvas_data.encode()).hexdigest()[:16]

    def _collect_webgl_info(self) -> None:
        """
        Collect WebGL-related information.

        In CLI mode, we provide simulated WebGL data based on
        system characteristics for fingerprint consistency analysis.
        """
        fp = self._fingerprint
        system = platform.system().lower()

        # Simulate WebGL vendor/renderer based on OS
        webgl_profiles = {
            "linux": {
                "vendor": "Mesa/X.org",
                "renderer": "llvmpipe (LLVM 15.0.7, 256 bits)",
                "version": "OpenGL ES 3.0 Mesa 23.0.0",
            },
            "darwin": {
                "vendor": "Apple Inc.",
                "renderer": "Apple M1",
                "version": "OpenGL ES 3.0 Apple Metal",
            },
            "windows": {
                "vendor": "Google Inc. (NVIDIA)",
                "renderer": "ANGLE (NVIDIA, NVIDIA GeForce GTX 1060 Direct3D11 vs_5_0 ps_5_0)",
                "version": "OpenGL ES 2.0 (ANGLE 2.1.0)",
            },
        }

        profile = webgl_profiles.get(system, webgl_profiles["linux"])
        fp.webgl_vendor = profile["vendor"]
        fp.webgl_renderer = profile["renderer"]
        fp.webgl_version = profile["version"]

        # Simulate a subset of common extensions
        fp.webgl_extensions = self.COMMON_WEBGL_EXTENSIONS[:12]

    def _collect_audio_fingerprint(self) -> None:
        """
        Generate an audio context fingerprint hash.

        Simulates AudioContext fingerprinting by hashing
        system-specific audio characteristics.
        """
        fp = self._fingerprint
        audio_data = "|".join([
            fp.os_info,
            fp.cpu_arch,
            fp.python_version,
            fp.hostname,
            fp.hardware_concurrency.__str__(),
        ])
        fp.audio_hash = hashlib.sha256(
            audio_data.encode() + b"audio_context"
        ).hexdigest()[:16]

    def _collect_font_info(self) -> None:
        """
        Detect available system fonts.

        Checks common font directories for available fonts.
        """
        fp = self._fingerprint
        detected = []

        font_dirs = []
        system = platform.system().lower()

        if system == "linux":
            font_dirs = [
                "/usr/share/fonts",
                "/usr/local/share/fonts",
                os.path.expanduser("~/.fonts"),
                os.path.expanduser("~/.local/share/fonts"),
            ]
        elif system == "darwin":
            font_dirs = [
                "/Library/Fonts",
                "/System/Library/Fonts",
                os.path.expanduser("~/Library/Fonts"),
            ]
        elif system == "windows":
            font_dirs = [
                os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"),
            ]

        for font_dir in font_dirs:
            if os.path.exists(font_dir):
                for root, dirs, files in os.walk(font_dir):
                    for f in files:
                        if f.lower().endswith((".ttf", ".otf", ".ttc", ".woff", ".woff2")):
                            font_name = os.path.splitext(f)[0]
                            if font_name and font_name not in detected:
                                detected.append(font_name)

        fp.fonts_detected = sorted(detected)[:50]  # Limit to 50

    def _collect_plugin_info(self) -> None:
        """Collect browser plugin information."""
        fp = self._fingerprint
        # In CLI mode, simulate common plugins
        fp.plugins = self.COMMON_PLUGINS[:3]

    def _collect_privacy_info(self) -> None:
        """Collect privacy-related settings."""
        fp = self._fingerprint
        fp.do_not_track = "1"  # Assume DNT is enabled
        fp.cookies_enabled = True
        fp.local_storage = True
        fp.session_storage = True
        fp.indexed_db = True

    def _collect_math_fingerprint(self) -> None:
        """
        Collect math operation results for fingerprinting.

        Different CPUs/FPUs may produce slightly different results
        for certain math operations.
        """
        fp = self._fingerprint
        fp.math_constants = {
            "acos(-1)": math.acos(-1),
            "acosh(2)": math.acosh(2),
            "asin(0.5)": math.asin(0.5),
            "atanh(0.5)": math.atanh(0.5),
            "cbrt(27)": 27 ** (1/3) if hasattr(math, "cbrt") else 27 ** (1/3),
            "cos(0)": math.cos(0),
            "exp(1)": math.exp(1),
            "expm1(1)": math.expm1(1),
            "log(2)": math.log(2),
            "log10(10)": math.log10(10),
            "log2(2)": math.log2(2),
            "sin(1)": math.sin(1),
            "sqrt(2)": math.sqrt(2),
            "tan(1)": math.tan(1),
            "hypot(3, 4)": math.hypot(3, 4),
            "gamma(0.5)": math.gamma(0.5) if hasattr(math, "gamma") else 0,
            "erf(1)": math.erf(1) if hasattr(math, "erf") else 0,
        }

    def _collect_error_fingerprint(self) -> None:
        """
        Collect error message fingerprints.

        Different browsers/engines produce different error messages.
        """
        fp = self._fingerprint
        errors = {}

        # Test various error conditions
        try:
            eval("undefined_variable_xyz")  # noqa: S307
        except Exception as e:
            errors["undefined_variable"] = str(type(e).__name__)

        try:
            None.some_property  # type: ignore
        except Exception as e:
            errors["null_property"] = str(type(e).__name__)

        try:
            json.loads("{invalid json}")
        except Exception as e:
            errors["json_parse"] = str(type(e).__name__)

        try:
            int("not_a_number")
        except Exception as e:
            errors["int_parse"] = str(type(e).__name__)

        try:
            [][0]
        except Exception as e:
            errors["index_out_of_range"] = str(type(e).__name__)

        try:
            1 / 0
        except Exception as e:
            errors["division_by_zero"] = str(type(e).__name__)

        try:
            import nonexistent_module_xyz  # type: ignore
        except Exception as e:
            errors["import_error"] = str(type(e).__name__)

        fp.error_messages = errors
