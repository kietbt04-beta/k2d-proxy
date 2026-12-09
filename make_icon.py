"""Ve icon.ico cho K2D Proxy: ky hieu rieng, khong chu. Sua mau/hinh o day roi chay lai."""
import struct
from PyQt5.QtCore import Qt, QRectF, QPointF, QBuffer, QByteArray, QIODevice
from PyQt5.QtGui import (QImage, QPainter, QColor, QLinearGradient, QRadialGradient, QBrush,
                         QPainterPath, QPen, QGuiApplication)

app = QGuiApplication([])

def grad(x1, y1, x2, y2, *colors):
    g = QLinearGradient(QPointF(x1, y1), QPointF(x2, y2))
    for i, c in enumerate(colors):
        g.setColorAt(i / (len(colors) - 1), QColor(c))
    return g

# Ky hieu: chu K (than + hai nhanh re) nam trong cung chu D (cung ben phai).
# Hai nut o dau nhanh = hai chang trung gian cua proxy; than = nguoi dung.
STEM_X, TOP, BOT = 86, 60, 196
MID = QPointF(STEM_X, 128)
A, B = QPointF(158, 64), QPointF(158, 192)

def mark_paths():
    stem = QPainterPath(QPointF(STEM_X, TOP)); stem.lineTo(STEM_X, BOT)
    legs = QPainterPath(A); legs.lineTo(MID); legs.lineTo(B)
    bowl = QPainterPath(A); bowl.cubicTo(QPointF(214, 80), QPointF(214, 176), B)
    return stem, legs, bowl

def render(size):
    img = QImage(size, size, QImage.Format_ARGB32)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    p.scale(size / 256, size / 256)
    # nen: khoi toi + vien chuyen sac
    p.setPen(QPen(QBrush(grad(0, 0, 256, 256, "#6ff2da", "#0d9e87", "#2ee6c5")), 7))
    p.setBrush(grad(0, 0, 120, 256, "#14423b", "#0a1f1d", "#040b0b"))
    p.drawRoundedRect(QRectF(7, 7, 242, 242), 56, 56)
    glow = QRadialGradient(QPointF(140, 120), 130)
    glow.setColorAt(0, QColor(46, 230, 197, 70))
    glow.setColorAt(1, QColor(46, 230, 197, 0))
    p.setPen(Qt.NoPen); p.setBrush(glow)
    p.drawRoundedRect(QRectF(11, 11, 234, 234), 52, 52)

    # Khien VPN bao quanh ky hieu relay (K trong D) cua proxy
    shield = QPainterPath(QPointF(128, 30))
    shield.cubicTo(150, 44, 176, 50, 202, 50)
    shield.lineTo(202, 118)
    shield.cubicTo(202, 168, 168, 204, 128, 226)
    shield.cubicTo(88, 204, 54, 168, 54, 118)
    shield.lineTo(54, 50)
    shield.cubicTo(80, 50, 106, 44, 128, 30)
    p.setBrush(QColor(46, 230, 197, 26))
    p.setPen(QPen(QColor(46, 230, 197, 50), 22, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
    p.drawPath(shield)
    p.setBrush(QColor(46, 230, 197, 22))
    p.setPen(QPen(QBrush(grad(54, 30, 202, 226, "#d9fff7", "#2ee6c5", "#0d9e87")), 9, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
    p.drawPath(shield)

    p.save()
    p.translate(128, 122)
    p.scale(0.62, 0.62)
    p.translate(-132, -128)
    stem, legs, bowl = mark_paths()
    pen_g = grad(70, 50, 200, 206, "#ffffff", "#2ee6c5", "#0fb89c")
    for path, w in ((stem, 22), (legs, 22), (bowl, 16)):
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QBrush(pen_g), w, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPath(path)
    for pt, r in ((A, 21), (B, 21)):
        p.setPen(QPen(QColor("#06201b"), 6))
        p.setBrush(grad(pt.x() - r, pt.y() - r, pt.x() + r, pt.y() + r, "#ffffff", "#8cf5e3"))
        p.drawEllipse(pt, r, r)
        p.setPen(Qt.NoPen); p.setBrush(QColor("#0fb89c"))
        p.drawEllipse(pt, 8, 8)
    p.setPen(QPen(QColor("#06201b"), 6))
    p.setBrush(QColor("#2ee6c5"))
    p.drawEllipse(MID, 13, 13)
    p.restore()
    p.end()
    return img

def png(img):
    data = QByteArray()
    buf = QBuffer(data)
    buf.open(QIODevice.WriteOnly)
    img.save(buf, "PNG")
    return bytes(data)

sizes = (16, 24, 32, 48, 64, 128, 256)
big = render(512)
blobs = [png(big.scaled(s, s, Qt.KeepAspectRatio, Qt.SmoothTransformation)) for s in sizes]
offset = 6 + 16 * len(sizes)
head = struct.pack("<HHH", 0, 1, len(sizes))
for s, b in zip(sizes, blobs):
    head += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(b), offset)
    offset += len(b)
open("icon.ico", "wb").write(head + b"".join(blobs))
render(256).save("icon-preview.png")
