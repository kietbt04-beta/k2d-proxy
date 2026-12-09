"""Tao K2DProxy-gui-di.zip sach: khong co data, key hay mat khau cua may nay."""
import zipfile
from pathlib import Path

src = Path(__file__).resolve().parent
used, out = src.parent / "K2DProxy", src.parent / "K2DProxy-gui-di.zip"
env = "DEFAULT_PROXY_USER=proxyuser\nDEFAULT_PROXY_PASS=doi-mat-khau-nay\nALLOW_LAN=false\nBASE_PORT=30001\n"
guide = r"""HUONG DAN CAI DAT K2D PROXY

1. Giai nen TOAN BO ra mot thu muc (vi du D:\K2DProxy). Khong chay thang trong file zip.
2. Cai Docker Desktop: https://www.docker.com/products/docker-desktop/
   Neu Docker bao thieu ao hoa: chay "wsl --install --no-distribution" bang quyen admin roi khoi dong lai may.
3. Mo Docker Desktop, doi "Engine running".
4. Bam dup K2DProxy.exe. Lan dau app tu tao image (can mang, mat vai phut).
5. Vao "Cai dat" doi mat khau proxy.
6. Chon hang VPN, nhap service username/password CUA BAN, bam Luu key.
7. Chon quoc gia, server, Tao proxy, Bat, roi bam IP de kiem tra.

ExpressVPN: tu tai file .ovpn (UDP) tu tai khoan va chep vao expressvpn_ovpn.

CAP NHAT: dong app, giai nen ban moi ra thu muc moi, chep .env va thu muc data tu ban cu sang.
"""

tmp = out.with_suffix(".tmp")
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
    def tree(folder, arc):
        for p in folder.rglob("*"):
            if p.is_file() and p.name != "auth.txt":
                z.write(p, f"K2DProxy/{arc}{p.relative_to(folder).as_posix()}")

    tree(src / "dist" / "K2DProxy", "")  # ban build sach
    tree(src / "docker", "docker/")
    z.write(src / "icon.ico", "K2DProxy/icon.ico")
    # Chi kem file cong khai cua 3 hang; ExpressVPN la file rieng theo tai khoan
    for n in ("nordvpn_ovpn", "surfshark_ovpn", "pia_ovpn"):
        tree(used / n, n + "/")
    z.writestr("K2DProxy/expressvpn_ovpn/", "")
    z.writestr("K2DProxy/.env", env)
    z.writestr("K2DProxy/HUONG_DAN.txt", guide)
tmp.replace(out)
print(f"Xong: {out} ({out.stat().st_size / 1e6:.0f} MB)")
