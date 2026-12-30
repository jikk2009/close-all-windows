"""关窗图标：低饱和暖色（米杏底 + 可可棕窗框 + 陶土棕 X），不使用任何外部图片。"""
from PIL import Image, ImageDraw
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(BASE), "assets")

S = 1024
M = 40
R = 210


def vgrad(c1, c2):
    g = Image.new("RGB", (1, S))
    for y in range(S):
        t = y / (S - 1)
        g.putpixel((0, y), tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return g.resize((S, S))


mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([M, M, S - M, S - M], radius=R, fill=255)

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
img.paste(vgrad((247, 236, 222), (227, 205, 184)), (0, 0), mask)
d = ImageDraw.Draw(img)

# 窗口：可可棕描边
left, top, right, bottom = 196, 232, 804, 704
line = (111, 79, 64, 255)
d.rounded_rectangle([left, top, right, bottom], radius=46, outline=line, width=42)
d.line([(left + 10, top + 126), (right - 10, top + 126)], fill=line, width=34)
d.ellipse([left + 48, top + 44, left + 88, top + 84], fill=(196, 152, 120, 255))

# 右下角：陶土棕圆底 + 米杏色 X
cx, cy, r = 744, 730, 170
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(165, 112, 88, 255))
arm, w = 82, 74
mark = (247, 236, 222, 255)
for sx, sy in ((1, 1), (1, -1)):
    d.line([(cx - arm * sx, cy - arm * sy), (cx + arm * sx, cy + arm * sy)],
           fill=mark, width=w)
for px, py in ((cx - arm, cy - arm), (cx + arm, cy + arm), (cx - arm, cy + arm), (cx + arm, cy - arm)):
    rr = w // 2
    d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=mark)

base = img.resize((256, 256), Image.LANCZOS)
base.save(os.path.join(OUT, "icon-preview.png"))
base.save(os.path.join(OUT, "closeall.ico"), format="ICO",
          sizes=[(16, 16), (20, 20), (24, 24), (32, 32), (40, 40), (48, 48),
                 (64, 64), (96, 96), (128, 128), (256, 256)])
print("ok")
