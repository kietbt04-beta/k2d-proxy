"""Provider badges + cờ quốc gia (ảnh thật, không dựa emoji — Windows hay hiện AF)."""

from __future__ import annotations

import urllib.request
from pathlib import Path

from PyQt5.QtCore import QPointF, QRectF, Qt
from PyQt5.QtSvg import QSvgRenderer
from PyQt5.QtGui import QColor, QFont, QIcon, QPainter, QPainterPath, QPen, QPixmap, QPolygonF

from app.vpn_credentials import (
    VPN_PROVIDER_EXPRESS,
    VPN_PROVIDER_NORD,
    VPN_PROVIDER_PIA,
    VPN_PROVIDER_SURFSHARK,
)

PROVIDER_META = {
    VPN_PROVIDER_NORD: {"label": "NordVPN", "color": "#4687FF", "letter": "N"},
    VPN_PROVIDER_SURFSHARK: {"label": "Surfshark", "color": "#1ECDB2", "letter": "S"},
    VPN_PROVIDER_PIA: {"label": "PIA", "color": "#4CAF50", "letter": "P"},
    VPN_PROVIDER_EXPRESS: {"label": "ExpressVPN", "color": "#DA291C", "letter": "E"},
}

FLAG_CODE = {
    "uk": "gb",
    "en": "gb",
}

_FLAGS_DIR = Path(__file__).resolve().parent / "assets" / "flags"
_flag_cache: dict[str, QIcon] = {}


def _flags_dir() -> Path:
    _FLAGS_DIR.mkdir(parents=True, exist_ok=True)
    return _FLAGS_DIR


def normalize_flag_cc(country_code: str) -> str:
    raw = (country_code or "").lower().strip()
    if len(raw) != 2 or not raw.isalpha():
        return ""
    return FLAG_CODE.get(raw, raw)


def _rounded_badge(color: str, letter: str, size: int = 28) -> QPixmap:
    pm = QPixmap(size, size)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setBrush(QColor(color))
    p.setPen(Qt.NoPen)
    p.drawRoundedRect(0, 0, size, size, 7, 7)
    p.setPen(QColor("#ffffff"))
    font = QFont("Segoe UI", max(9, size // 2 - 2))
    font.setBold(True)
    p.setFont(font)
    p.drawText(pm.rect(), Qt.AlignCenter, letter)
    p.end()
    return pm


_LOGOS_DIR = Path(__file__).resolve().parent / "assets" / "logos"
_logo_cache: dict[str, QPixmap] = {}


def _logo_badge(provider_id: str, color: str, size: int) -> QPixmap | None:
    """Huy hieu mau hang + bieu tuong that cua hang (SVG, to trang)."""
    svg = _LOGOS_DIR / f"{provider_id}.svg"
    if not svg.is_file():
        return None
    key = f"{provider_id}:{size}"
    if key in _logo_cache:
        return _logo_cache[key]
    try:
        data = svg.read_text(encoding="utf-8").replace("<path ", '<path fill="#ffffff" ', 1)
        renderer = QSvgRenderer(data.encode("utf-8"))
        if not renderer.isValid():
            return None
    except Exception:
        return None
    scale = 4
    px = size * scale
    pm = QPixmap(px, px)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setBrush(QColor(color))
    p.setPen(Qt.NoPen)
    p.drawRoundedRect(0, 0, px, px, 7 * scale, 7 * scale)
    pad = px * 0.13
    renderer.render(p, QRectF(pad, pad, px - 2 * pad, px - 2 * pad))
    p.end()
    pm = pm.scaled(size * 2, size * 2, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    _logo_cache[key] = pm
    return pm


def provider_icon(provider_id: str, size: int = 28) -> QIcon:
    meta = PROVIDER_META.get(provider_id)
    if not meta:
        return QIcon(_rounded_badge("#64748b", "?", size))
    badge = _logo_badge(provider_id, meta["color"], size)
    if badge is not None:
        return QIcon(badge)
    return QIcon(_rounded_badge(meta["color"], meta["letter"], size))


def provider_chip_text(provider_id: str) -> str:
    return PROVIDER_META.get(provider_id, {}).get("label", provider_id)


BRAND = "#2ee6c5"


def nav_action_icon(kind: str, size: int = 22) -> QIcon:
    """Bo icon duong net dong nhat mau thuong hieu K2D (ve tren luoi 24x24)."""
    scale = 4  # ve lon roi thu nho de nhin muot tren man hinh do phan giai cao
    px = size * scale
    pm = QPixmap(px, px)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.scale(px / 24.0, px / 24.0)
    col = QColor(BRAND)
    fill = QColor(46, 230, 197, 55)
    pen = QPen(col, 1.9, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
    p.setPen(pen)
    p.setBrush(Qt.NoBrush)

    def line(x1, y1, x2, y2):
        p.drawLine(QPointF(x1, y1), QPointF(x2, y2))

    if kind in ("start", "stop", "create"):
        p.setBrush(fill)
        if kind == "start":
            p.drawPolygon(QPolygonF([QPointF(7, 4.5), QPointF(7, 19.5), QPointF(19.5, 12)]))
        elif kind == "stop":
            p.drawRoundedRect(QRectF(5.5, 5.5, 13, 13), 3, 3)
        else:
            p.drawEllipse(QPointF(12, 12), 9, 9)
            line(12, 7.5, 12, 16.5)
            line(7.5, 12, 16.5, 12)

    elif kind == "check":  # qua cau: kiem tra IP
        p.drawEllipse(QPointF(12, 12), 9, 9)
        p.drawEllipse(QPointF(12, 12), 3.8, 9)
        line(3, 12, 21, 12)

    elif kind == "copy":
        p.drawRoundedRect(QRectF(8.5, 8.5, 11, 12), 2.5, 2.5)
        path = QPainterPath(QPointF(15.5, 5.5))
        path.lineTo(7, 5.5)
        path.quadTo(4.5, 5.5, 4.5, 8)
        path.lineTo(4.5, 15.5)
        p.drawPath(path)

    elif kind == "delete":
        line(4.5, 7, 19.5, 7)
        line(9.5, 7, 9.5, 4.8)
        line(9.5, 4.8, 14.5, 4.8)
        line(14.5, 4.8, 14.5, 7)
        body = QPainterPath(QPointF(6.5, 7))
        body.lineTo(7.4, 19)
        body.quadTo(7.5, 20.2, 8.8, 20.2)
        body.lineTo(15.2, 20.2)
        body.quadTo(16.5, 20.2, 16.6, 19)
        body.lineTo(17.5, 7)
        p.drawPath(body)
        line(10.2, 10.5, 10.2, 16.5)
        line(13.8, 10.5, 13.8, 16.5)

    elif kind == "docs":
        p.drawRoundedRect(QRectF(5, 3.5, 14, 17), 2.5, 2.5)
        for y, x2 in ((9, 15.5), (12.5, 15.5), (16, 12)):
            line(8.5, y, x2, y)

    elif kind == "settings":  # banh rang
        p.drawEllipse(QPointF(12, 12), 3.2, 3.2)
        p.drawEllipse(QPointF(12, 12), 6.6, 6.6)
        import math
        for i in range(8):
            ang = math.radians(i * 45)
            line(12 + 6.6 * math.cos(ang), 12 + 6.6 * math.sin(ang),
                 12 + 9.4 * math.cos(ang), 12 + 9.4 * math.sin(ang))

    elif kind == "docker":
        p.drawRoundedRect(QRectF(3.5, 8, 17, 11), 2.5, 2.5)
        line(3.5, 12, 20.5, 12)
        line(8, 5, 8, 8)
        line(16, 5, 16, 8)

    else:
        p.setBrush(fill)
        p.drawEllipse(QPointF(12, 12), 8, 8)

    p.end()
    pm.setDevicePixelRatio(1.0)
    return QIcon(pm.scaled(size * 2, size * 2, Qt.KeepAspectRatio, Qt.SmoothTransformation))



def _fallback_flag_pixmap(cc: str, size: int = 22) -> QPixmap:
    """Ô màu + mã ISO khi chưa tải được ảnh cờ."""
    w, h = size + 6, size
    pm = QPixmap(w, h)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    # palette ổn định theo hash mã nước
    hue = (sum(ord(c) for c in cc) * 37) % 360
    p.setBrush(QColor.fromHsv(hue, 140, 180))
    p.setPen(QColor("#94a3b8"))
    p.drawRoundedRect(0, 0, w - 1, h - 1, 3, 3)
    p.setPen(QColor("#ffffff"))
    font = QFont("Segoe UI", max(7, size // 3))
    font.setBold(True)
    p.setFont(font)
    p.drawText(pm.rect(), Qt.AlignCenter, cc.upper())
    p.end()
    return pm


def _download_flag(cc: str) -> Path | None:
    dest = _flags_dir() / f"{cc}.png"
    if dest.is_file() and dest.stat().st_size > 50:
        return dest
    url = f"https://flagcdn.com/w40/{cc}.png"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "K2DProxy/1.0"})
        with urllib.request.urlopen(req, timeout=4) as resp:
            data = resp.read()
        if data:
            dest.write_bytes(data)
            return dest
    except Exception:
        return None
    return None


def flag_icon(country_code: str, size: int = 22) -> QIcon:
    cc = normalize_flag_cc(country_code)
    if not cc:
        return QIcon(_fallback_flag_pixmap("??", size))

    key = f"{cc}:{size}"
    if key in _flag_cache:
        return _flag_cache[key]

    path = _download_flag(cc)
    if path and path.is_file():
        pm = QPixmap(str(path))
        if not pm.isNull():
            # tỷ lệ cờ ~ 4:3
            scaled = pm.scaled(
                size + 8,
                size,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
            icon = QIcon(scaled)
            _flag_cache[key] = icon
            return icon

    icon = QIcon(_fallback_flag_pixmap(cc, size))
    _flag_cache[key] = icon
    return icon


def country_list_label(country_code: str, country_name: str, count: int) -> str:
    """Chỉ tên nước — cờ dùng icon ảnh, không gắn emoji (tránh hiện AF AF)."""
    return f"{country_name}   ({count})"


def ensure_flags_cached(country_codes: list[str], workers: int = 12) -> None:
    """Tải song song ảnh cờ còn thiếu (không block từng cái)."""
    from concurrent.futures import ThreadPoolExecutor

    need: list[str] = []
    for code in country_codes:
        cc = normalize_flag_cc(code)
        if not cc:
            continue
        dest = _flags_dir() / f"{cc}.png"
        if not dest.is_file() or dest.stat().st_size < 50:
            need.append(cc)
    if not need:
        return
    # unique
    need = list(dict.fromkeys(need))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(_download_flag, need))


def prefetch_flags(country_codes: list[str]) -> None:
    ensure_flags_cached(country_codes)

