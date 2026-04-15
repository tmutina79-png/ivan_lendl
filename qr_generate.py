"""
Generátor QR kódu pro plakát Ivan Lendl
=========================================
1. Nasaďte index.html na web (GitHub Pages, Netlify, apod.)
2. Změňte proměnnou URL níže na vaši veřejnou adresu
3. Spusťte:  python3 qr_generate.py
4. Výsledný soubor qr_code.png vložte do CorelDRAW na plakát
"""

import qrcode
from PIL import Image

# ← Veřejná URL stránky (GitHub Pages)
URL = "https://tmutina79-png.github.io/ivan_lendl/"

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # nejvyšší odolnost
    box_size=20,
    border=3,
)
qr.add_data(URL)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img = img.resize((1200, 1200), Image.LANCZOS)
img.save("qr_code.png", dpi=(300, 300))

print(f"✅  QR kód uložen → qr_code.png  (1200×1200 px, 300 dpi)")
print(f"📎  Kódovaná URL : {URL}")
