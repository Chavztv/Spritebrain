"""Manga page (webtoon strip): run inside a folder with p1.jpg..p5.jpg.
Edit the bubble texts/positions below for each new story. Output: manga_page.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manga_draw import *
from PIL import Image, ImageDraw, ImageFont

PW, M, G = 1080, 40, 22
CW = PW - 2 * M

p = {i: Image.open(f"p{i}.jpg").convert("RGB") for i in range(1, 6)}

h1 = round(CW * 683 / 1024)
half = (CW - G) // 2
h4 = h1
h5 = 760
PH = M + h1 + G + half + G + h4 + G + h5 + M + 70
page = Image.new("RGB", (PW, PH), "white")
d = ImageDraw.Draw(page)

def place(img, x, y):
    page.paste(img, (x, y))
    d.rectangle((x, y, x + img.width - 1, y + img.height - 1), outline="black", width=6)

# Panel 1
a = fit(p[1], CW, h1)
s1 = CW / 1024
bubble(a, 430, 95, "Dante! Tulungan mo ako... nawala 'yung buong video ko!",
       tail=(640 * s1, 205 * s1), maxw=330)
y = M; place(a, M, y)

# Panels 2 and 3
y += h1 + G
b = fit(p[2], half, half); s2 = half / 800
bubble(b, 150, 80, "Kailan deadline?", tail=(410 * s2, 455 * s2), size=28, maxw=200)
place(b, M, y)
c = fit(p[3], half, half); s3 = half / 800
bubble(c, 370, 80, "...Bukas ng umaga.", tail=(395 * s3, 300 * s3), size=28, maxw=200)
place(c, M + half + G, y)

# Panel 4
y += half + G
e = fit(p[4], CW, h4); s4 = CW / 1024
bubble(e, 560, 85, "Upo ka. Gagawa tayo ng bago.", tail=(250 * s4, 240 * s4), maxw=300)
sfx(e, 300, 400, "TAK TAK TAK!")
place(e, M, y)

# Panel 5 (crop the 4:5 art to a wide strip around the faces)
y += h4 + G
f = fit(p[5], CW, h5, focus_y=0.3); s5 = CW / 644
off5 = (round(800 * s5) - h5) * 0.3
bubble(f, 250, 120, "Walang imposible... basta may AI.",
       tail=(185, 285), size=28, maxw=260, whisper=True)
place(f, M, y)

# title strip
ft = ImageFont.truetype(SFX_FONT, 40)
d.text((M, PH - M - 45), "DEADLINE", font=ft, fill="black")
fs = ImageFont.truetype(FONT, 24)
txt = "CHAVZ  x  Adam Solution"
d.text((PW - M - d.textlength(txt, font=fs), PH - M - 35), txt, font=fs, fill=(90, 90, 90))

page.save("manga_page.png")
print(page.size)
