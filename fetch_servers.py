"""Tai danh sach server OpenVPN cong khai cua NordVPN, Surfshark, PIA vao cac thu muc *_ovpn.
Khong can tai khoan. ExpressVPN: tu tai file .ovpn (UDP) tu tai khoan cua ban."""
import io
import sys
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

SOURCES = {
    "nordvpn_ovpn": "https://downloads.nordcdn.com/configs/archives/servers/ovpn.zip",
    "surfshark_ovpn": "https://my.surfshark.com/vpn/api/v1/server/configurations",
    "pia_ovpn": "https://www.privateinternetaccess.com/openvpn/openvpn.zip",
}
BAD = ("script-security", "up ", "down ", "plugin ", "route-up", "tls-verify", "auth-user-pass-verify")


def fetch(folder: str, url: str, root: Path) -> int:
    out = root / folder
    out.mkdir(exist_ok=True)
    if any(out.glob("*.ovpn")):
        print(f"{folder}: da co, bo qua")
        return 0
    print(f"{folder}: dang tai...")
    req = urllib.request.Request(url, headers={"User-Agent": "K2DProxy-setup"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    n = 0
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for info in zf.infolist():
            name = PurePosixPath(info.filename).name  # bo moi thu muc: khong the thoat ra ngoai
            low = name.lower()
            if info.is_dir() or "ovpn_tcp" in info.filename or "_tcp." in low or ".tcp." in low:
                continue
            if not low.endswith((".ovpn", ".crt", ".pem")):
                continue
            content = zf.read(info)
            if low.endswith(".ovpn"):
                lines = content.decode("utf-8", "replace").splitlines()
                if any(line.strip().startswith(BAD) for line in lines):
                    continue  # bo file co lenh chay script
                n += 1
            (out / name).write_bytes(content)
    print(f"{folder}: {n} server")
    return n


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    fail = 0
    for folder, url in SOURCES.items():
        try:
            fetch(folder, url, root)
        except Exception as e:  # mang loi, link doi...
            fail += 1
            print(f"{folder}: LOI {e}")
    sys.exit(1 if fail == len(SOURCES) else 0)
