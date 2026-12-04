from PIL import Image, ImageDraw
import math

p = r"C:\Users\prigget\Documents\CS1430\PioneerPete\PioneerPete"

# GPU-themed main click image
im = Image.new("RGBA", (535, 466), (11, 18, 38, 255))
d = ImageDraw.Draw(im)
d.rectangle((20, 20, 515, 446), outline=(40, 95, 170, 255), width=3)
for x in range(35, 520, 24):
    d.line((x, 25, x, 445), fill=(20, 55, 100, 255), width=2)
for y in range(40, 450, 30):
    d.line((25, y, 510, y), fill=(20, 55, 100, 255), width=2)
d.rounded_rectangle((115, 105, 420, 340), radius=35, fill=(35, 46, 66, 255), outline=(90, 170, 255, 255), width=12)
d.rounded_rectangle((145, 135, 390, 310), radius=20, fill=(12, 25, 45, 255), outline=(55, 110, 175, 255), width=6)
for cx, cy in [(220, 220), (315, 220)]:
    d.ellipse((cx-72, cy-72, cx+72, cy+72), fill=(18, 70, 120, 255), outline=(100, 220, 255, 255), width=7)
    d.ellipse((cx-18, cy-18, cx+18, cy+18), fill=(180, 240, 255, 255))
    for ang in range(0, 360, 90):
        x1 = cx + 18 * math.cos(math.radians(ang)); y1 = cy + 18 * math.sin(math.radians(ang))
        x2 = cx + 62 * math.cos(math.radians(ang+35)); y2 = cy + 62 * math.sin(math.radians(ang+35))
        d.polygon([(cx, cy), (x1, y1), (x2, y2)], fill=(50, 150, 220, 255))
d.rectangle((80, 155, 115, 205), fill=(220, 170, 80, 255)); d.rectangle((420, 155, 455, 205), fill=(220, 170, 80, 255))
for i in range(5):
    d.rectangle((55+i*12, 165, 62+i*12, 195), fill=(245, 190, 90, 255))
    d.rectangle((420+i*12, 165, 427+i*12, 195), fill=(245, 190, 90, 255))
d.line((420, 250, 490, 250, 490, 390, 450, 390), fill=(80, 200, 255, 255), width=12)
im.save(p + "\\pete.png")

# Datacenter-themed store upgrade
im = Image.new("RGBA", (240, 120), (18, 30, 55, 255)); d = ImageDraw.Draw(im)
d.rounded_rectangle((5, 5, 235, 115), radius=12, fill=(25, 45, 75, 255), outline=(70, 190, 255, 255), width=4)
for cx in (50, 120, 190):
    d.rounded_rectangle((cx-28, 18, cx+28, 102), radius=5, fill=(8, 18, 35, 255), outline=(90, 150, 210, 255), width=3)
    for y in (32, 46, 60, 74, 88):
        d.rectangle((cx-20, y, cx+20, y+7), fill=(30, 95, 145, 255))
        d.ellipse((cx+13, y+2, cx+17, y+6), fill=(80, 255, 180, 255))
d.polygon([(15, 108), (120, 68), (225, 108)], fill=(55, 130, 210, 255))
im.save(p + "\\Store.png")

# RAM-themed Mega Click upgrade
im = Image.new("RGBA", (120, 120), (8, 20, 38, 255)); d = ImageDraw.Draw(im)
d.rounded_rectangle((8, 22, 112, 98), radius=10, fill=(35, 75, 120, 255), outline=(100, 210, 255, 255), width=5)
d.rectangle((20, 34, 100, 86), fill=(10, 28, 52, 255))
for x in (28, 42, 56, 70, 84):
    d.rounded_rectangle((x, 43, x+8, 77), radius=3, fill=(80, 190, 255, 255))
    d.rectangle((x+2, 43, x+6, 55), fill=(180, 235, 255, 255))
for x in (16, 34, 52, 70, 88, 106):
    d.rectangle((x-3, 98, x+3, 112), fill=(220, 190, 100, 255))
d.line((20, 22, 100, 22), fill=(150, 255, 220, 255), width=3)
im.save(p + "\\cookie.png")
