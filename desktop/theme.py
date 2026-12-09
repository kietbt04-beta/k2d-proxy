"""NPT Night — nền đen + accent vàng."""

APP_NAME = "K2D Proxy"
APP_TAGLINE = "VPN → Local Proxy Pool"

# Re-export version for UI
try:
    from desktop.app_version import APP_VERSION
except Exception:  # pragma: no cover
    APP_VERSION = "0.0.0"

# Nền #0a0a0a · panel #141414/#1a1a1a · viền #2e2e2e · accent #2ee6c5
STYLE = """
* {
    font-family: "Segoe UI", "Be Vietnam Pro", sans-serif;
}
QMainWindow, QDialog {
    background-color: #0a0a0a;
    color: #f8fafc;
}
QWidget {
    background-color: transparent;
    color: #f8fafc;
    font-size: 13px;
}
QWidget#mainPane {
    background-color: #0a0a0a;
}
QFrame#sidebar {
    background-color: #111111;
    border-right: 1px solid #2e2e2e;
}
QLabel#brand {
    font-size: 20px;
    font-weight: 700;
    color: #2ee6c5;
}
QLabel#brandSub {
    font-size: 12px;
    color: #a3a3a3;
}
QPushButton#navBtn {
    background: transparent;
    color: #e5e5e5;
    border: none;
    border-radius: 8px;
    text-align: left;
    padding: 10px 12px;
    padding-left: 10px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#navBtn:hover {
    background: #1f1f1f;
    color: #ffffff;
}
QPushButton#navBtnPrimary {
    background: #2ee6c5;
    color: #000000;
    border: 1px solid #14c8aa;
    border-radius: 8px;
    text-align: left;
    padding: 10px 12px;
    font-size: 13px;
    font-weight: 700;
}
QPushButton#navBtnPrimary:hover {
    background: #14c8aa;
}
QFrame#statCard {
    background: #141414;
    border: 1px solid #2e2e2e;
    border-radius: 10px;
}
QLabel#statValue {
    font-size: 22px;
    font-weight: 700;
    color: #ffffff;
}
QLabel#statValueOn { color: #2ee6c5; font-size: 22px; font-weight: 700; }
QLabel#statValueOff { color: #e5e5e5; font-size: 22px; font-weight: 700; }
QLabel#statValueErr { color: #f87171; font-size: 22px; font-weight: 700; }
QLabel#statLabel {
    font-size: 11px;
    color: #a3a3a3;
    font-weight: 700;
    letter-spacing: 0.4px;
}
QLabel#pageTitle {
    font-size: 22px;
    font-weight: 700;
    color: #fafafa;
}
QLabel#pageSub {
    font-size: 13px;
    color: #a3a3a3;
}
QTableWidget {
    background: #141414;
    alternate-background-color: #0f0f0f;
    border: 1px solid #2e2e2e;
    border-radius: 10px;
    gridline-color: transparent;
    selection-background-color: #262626;
    selection-color: #a7f8ea;
    font-size: 13px;
    color: #ffffff;
    outline: none;
}
QHeaderView::section {
    background: #1a1a1a;
    color: #e5e5e5;
    border: none;
    border-bottom: 1px solid #2e2e2e;
    padding: 9px 8px;
    font-weight: 700;
    font-size: 12px;
}
QHeaderView::section:hover {
    background: #262626;
    color: #2ee6c5;
}
QPushButton {
    background: #262626;
    color: #ffffff;
    border: 1px solid #3a3a3a;
    border-radius: 7px;
    padding: 6px 12px;
    min-height: 24px;
    font-size: 13px;
}
QPushButton:hover { background: #333333; }
QPushButton#btnGhost {
    background: #1a1a1a;
    color: #e5e5e5;
    border: 1px solid #2e2e2e;
    border-radius: 6px;
    padding: 4px 10px;
    min-height: 22px;
    max-height: 26px;
    font-size: 12px;
}
QPushButton#btnGhost:hover {
    color: #ffffff;
    background: #262626;
}
QPushButton#btnMini {
    min-height: 28px;
    max-height: 28px;
    padding: 0 14px;
    font-size: 12px;
    font-weight: 700;
    border-radius: 6px;
    border: none;
    background: #333333;
    color: #ffffff;
    text-align: center;
}
QPushButton#btnMini:hover { background: #404040; }
QPushButton#btnMini:disabled {
    background: #1f1f1f;
    color: #737373;
}
QPushButton#btnMiniStart {
    background: #2ee6c5;
    color: #000000;
}
QPushButton#btnMiniStart:hover { background: #14c8aa; }
QPushButton#btnMiniStart:disabled {
    background: #1f1f1f;
    color: #525252;
}
QPushButton#btnMiniStop {
    background: #dc2626;
    color: #ffffff;
}
QPushButton#btnMiniStop:hover { background: #ef4444; }
QPushButton#btnMiniStop:disabled {
    background: #1f1f1f;
    color: #525252;
}
QPushButton#btnMiniIp {
    background: #2563eb;
    color: #ffffff;
}
QPushButton#btnMiniIp:hover { background: #3b82f6; }
QPushButton#btnMiniIp:disabled {
    background: #1f1f1f;
    color: #525252;
}
QPushButton#btnMiniMuted {
    background: #333333;
    color: #ffffff;
}
QPushButton#btnMiniMuted:hover { background: #404040; }
QPushButton#btnMiniLocked {
    background: #141414;
    color: #525252;
    border: 1px solid #2e2e2e;
    border-left: 4px solid #737373;
    border-radius: 6px;
    min-height: 28px;
    max-height: 28px;
    padding: 0 10px;
    font-size: 12px;
    font-weight: 700;
}
QPushButton#btnMiniLocked:disabled {
    background: #141414;
    color: #525252;
    border: 1px solid #2e2e2e;
    border-left: 4px solid #404040;
}
QFrame#actionSep {
    background: #3a3a3a;
    max-width: 1px;
    min-width: 1px;
    margin: 6px 4px;
}
QListWidget {
    background: #111111;
    border: 1px solid #2e2e2e;
    border-radius: 8px;
    outline: none;
    padding: 4px;
    font-size: 13px;
    color: #fafafa;
}
QListWidget::item {
    padding: 8px 10px;
    border-radius: 6px;
    margin: 1px 0;
    color: #fafafa;
    background: transparent;
}
QListWidget::item:selected {
    background: #262626;
    color: #2ee6c5;
    border: 1px solid #2ee6c5;
}
QListWidget::item:hover:!selected {
    background: #1f1f1f;
    color: #ffffff;
}
QListWidget::indicator {
    width: 16px;
    height: 16px;
    border-radius: 3px;
    border: 1px solid #525252;
    background: #111111;
}
QListWidget::indicator:checked {
    background: #2ee6c5;
    border-color: #14c8aa;
}
QStatusBar {
    background: #111111;
    color: #e5e5e5;
    border-top: 1px solid #2e2e2e;
    font-size: 12px;
}
QProgressBar {
    background: #1a1a1a;
    border: 1px solid #2e2e2e;
    border-radius: 6px;
    height: 18px;
    min-height: 18px;
    text-align: center;
    color: #0a0a0a;
    font-weight: 700;
    font-size: 12px;
}
QProgressBar::chunk {
    background: #2ee6c5;
    border-radius: 5px;
}
QLineEdit, QSpinBox, QComboBox {
    background: #111111;
    border: 1px solid #2e2e2e;
    border-radius: 8px;
    padding: 8px 12px;
    color: #ffffff;
    font-size: 13px;
    selection-background-color: #0b5e52;
}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
    border: 1px solid #2ee6c5;
    background: #111111;
}
QSpinBox {
    padding-right: 28px;
}
QSpinBox::up-button, QSpinBox::down-button {
    subcontrol-origin: border;
    width: 26px;
    background: #2ee6c5;
    border: none;
}
QSpinBox::up-button {
    subcontrol-position: top right;
    border-top-right-radius: 7px;
    margin: 1px 1px 0 0;
}
QSpinBox::down-button {
    subcontrol-position: bottom right;
    border-bottom-right-radius: 7px;
    margin: 0 1px 1px 0;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background: #14c8aa;
}
QSpinBox::up-button:pressed, QSpinBox::down-button:pressed {
    background: #0d9e87;
}
QSpinBox::up-button:disabled, QSpinBox::down-button:disabled {
    background: #333333;
}
QSpinBox::up-arrow {
    width: 0;
    height: 0;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-bottom: 6px solid #000000;
}
QSpinBox::down-arrow {
    width: 0;
    height: 0;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid #000000;
}
QSpinBox::up-arrow:disabled, QSpinBox::down-arrow:disabled {
    border-bottom-color: #737373;
    border-top-color: #737373;
}
QCheckBox { spacing: 8px; color: #fafafa; }
QCheckBox::indicator {
    width: 16px; height: 16px;
    border-radius: 4px;
    border: 1px solid #2e2e2e;
    background: #111111;
}
QCheckBox::indicator:checked {
    background: #2ee6c5;
    border-color: #14c8aa;
}
QDialogButtonBox QPushButton {
    min-width: 88px;
    padding: 8px 14px;
}
QPushButton#btnIntervalStep {
    background: #2ee6c5;
    color: #000000;
    border: none;
    border-radius: 8px;
    font-size: 20px;
    font-weight: 800;
    min-height: 36px;
    max-height: 36px;
    padding: 0;
}
QPushButton#btnIntervalStep:hover {
    background: #14c8aa;
}
QPushButton#btnIntervalStep:pressed {
    background: #0d9e87;
}
QPushButton#btnIntervalStep:disabled {
    background: #333333;
    color: #737373;
}
QScrollBar:vertical {
    background: #111111;
    width: 10px;
    margin: 2px;
}
QScrollBar::handle:vertical {
    background: #3a3a3a;
    border-radius: 4px;
    min-height: 28px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QPushButton#btnCreate {
    background: #2ee6c5;
    color: #000000;
    border: 1px solid #14c8aa;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 700;
    font-size: 13px;
    min-height: 30px;
}
QPushButton#btnCreate:hover { background: #14c8aa; }
QPushButton#btnCreate:disabled {
    /* Vẫn nhìn giống nút vàng — chỉ mờ đi, kèm viền vàng để biết là nút */
    background: #3f3f3f;
    color: #d4d4d4;
    border: 1px solid #2ee6c5;
}
QPushButton#btnCreate:disabled:hover {
    background: #4a4a4a;
}
QFrame#sideStat {
    background: #141414;
    border: 1px solid #2e2e2e;
    border-radius: 8px;
}
QFrame#providerBox {
    background: #141414;
    border: 1px solid #2e2e2e;
    border-radius: 12px;
}
QLabel#providerTitle {
    font-size: 12px;
    font-weight: 700;
    color: #e5e5e5;
    letter-spacing: 0.4px;
}
QLabel#providerNote {
    color: #2ee6c5;
    font-size: 12px;
    font-weight: 600;
    padding: 2px 0 4px 0;
}
QPushButton#providerChip {
    background: #1a1a1a;
    color: #f5f5f5;
    border: 1px solid #2e2e2e;
    border-radius: 8px;
    padding: 7px 14px;
    font-weight: 700;
    font-size: 13px;
    min-height: 34px;
    max-height: 36px;
}
QPushButton#providerChip:hover {
    background: #262626;
    color: #ffffff;
}
QPushButton#providerChip:checked {
    background: #262626;
    color: #2ee6c5;
    border: 1px solid #2ee6c5;
}
QLabel#credHintOk { color: #2ee6c5; font-size: 13px; font-weight: 700; }
QLabel#credHintWarn { color: #fbbf24; font-size: 13px; font-weight: 700; }
QRadioButton { color: #fafafa; spacing: 8px; }
QRadioButton::indicator {
    width: 18px; height: 18px;
    border-radius: 9px;
    border: 2px solid #525252;
    background: #1a1a1a;
}
QRadioButton::indicator:hover {
    border-color: #2ee6c5;
}
QRadioButton::indicator:checked {
    background: #2ee6c5;
    border: 2px solid #2ee6c5;
}
QRadioButton:disabled { color: #525252; }
"""
