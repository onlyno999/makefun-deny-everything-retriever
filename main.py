"""Deny Everything, rebuilt after the bounty opened.

A golden retriever sits in the crater of a sofa cushion that has
burst like popcorn, stuffing on every surface, wearing the calm
face of a dog who is certain nothing happened. Pure standard
library PNG writer, 1024x1024.
"""
import os
import random
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)
random.seed(11)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, c)


def tri(ax, ay, bx, by, cx, cy, c):
    area = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    for y in range(min(ay, by, cy), max(ay, by, cy) + 1):
        for x in range(min(ax, bx, cx), max(ax, bx, cx) + 1):
            w1 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / area
            w2 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / area
            if w1 >= 0 and w2 >= 0 and w1 + w2 <= 1:
                put(x, y, c)


def line(x0, y0, x1, y1, wdt, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        ellipse(x0 + (x1 - x0) * s // steps,
                y0 + (y1 - y0) * s // steps, wdt, wdt, c)


def fluff(cx, cy, r):
    for dx, dy, rr in ((0, 0, r), (-r, r // 3, r * 2 // 3),
                       (r, r // 3, r * 2 // 3), (0, -r // 2, r * 2 // 3)):
        ellipse(cx + dx, cy + dy, rr, rr * 3 // 4, (250, 250, 246))
    ellipse(cx - r // 3, cy - r // 3, r // 3, r // 4, (255, 255, 255))


def room():
    rect(0, 0, W, 720, (240, 228, 208))          # wall
    rect(0, 720, W, H, (178, 134, 94))           # floor
    for i in range(6):
        rect(0, 720 + i * 52, W, 724 + i * 52, (152, 110, 74))
    # picture knocked crooked by the blast
    tri(90, 112, 332, 82, 346, 300, (122, 86, 54))
    tri(90, 112, 346, 300, 106, 330, (122, 86, 54))
    tri(116, 132, 314, 106, 326, 282, (198, 222, 234))
    tri(116, 132, 326, 282, 130, 306, (198, 222, 234))
    ellipse(252, 166, 34, 34, (252, 206, 82))
    # rug under the sofa, already dusted with stuffing
    ellipse(512, 900, 430, 86, (168, 84, 76))
    ellipse(512, 900, 360, 64, (188, 104, 92))


def sofa():
    rect(120, 380, 904, 640, (76, 118, 142))     # back
    rect(120, 380, 904, 422, (90, 134, 158))
    rect(80, 500, 220, 800, (66, 104, 126))      # arms
    rect(804, 500, 944, 800, (66, 104, 126))
    ellipse(150, 510, 70, 42, (90, 134, 158))
    ellipse(874, 510, 70, 42, (90, 134, 158))
    rect(150, 640, 874, 810, (66, 104, 126))     # base
    rect(170, 810, 220, 870, (92, 64, 42))       # legs
    rect(804, 810, 854, 870, (92, 64, 42))
    rect(220, 560, 400, 690, (98, 148, 172))     # intact cushions
    rect(624, 560, 804, 690, (98, 148, 172))
    # the middle cushion, peeled open like a banana
    tri(400, 690, 512, 556, 400, 556, (98, 148, 172))
    tri(624, 690, 512, 556, 624, 556, (98, 148, 172))
    tri(400, 690, 512, 556, 512, 702, (72, 112, 136))
    tri(624, 690, 512, 556, 512, 702, (72, 112, 136))
    for cx, cy, r in ((512, 600, 92), (438, 642, 62), (586, 642, 62),
                       (512, 662, 72), (398, 600, 44), (626, 600, 44)):
        fluff(cx, cy, r)
    for x, y in ((378, 518), (652, 498), (348, 622), (682, 632),
                 (512, 466)):                    # flying stitches
        line(x - 16, y, x + 16, y, 4, (242, 242, 232))
        line(x, y - 16, x, y + 16, 4, (242, 242, 232))


def dog():
    gold, dark, cream = (234, 180, 94), (198, 140, 64), (252, 232, 198)
    line(642, 642, 762, 562, 26, gold)           # innocent wagging tail
    ellipse(770, 554, 34, 26, cream)
    ellipse(392, 692, 62, 74, gold)              # haunches
    ellipse(632, 692, 62, 74, gold)
    ellipse(512, 592, 150, 140, gold)            # chest-out body
    ellipse(512, 622, 92, 104, cream)
    rect(448, 662, 492, 770, gold)               # very proper front legs
    rect(532, 662, 576, 770, gold)
    ellipse(470, 778, 34, 18, cream)
    ellipse(554, 778, 34, 18, cream)
    ellipse(378, 764, 44, 20, cream)
    ellipse(646, 764, 44, 20, cream)
    for x in (458, 482, 542, 566):
        line(x, 766, x, 788, 3, dark)
    ellipse(512, 394, 118, 104, gold)            # head high
    ellipse(404, 422, 40, 86, dark)              # flopped ears
    ellipse(620, 422, 40, 86, dark)
    ellipse(512, 454, 66, 48, cream)             # muzzle
    ellipse(512, 430, 26, 18, (54, 42, 38))      # nose
    line(512, 448, 512, 468, 4, (54, 42, 38))
    line(512, 474, 484, 462, 4, (54, 42, 38))    # tiny smug smile
    line(512, 474, 540, 462, 4, (54, 42, 38))
    for cx in (462, 562):                        # eyes looking away
        ellipse(cx, 386, 20, 24, (255, 255, 255))
        ellipse(cx - 9, 382, 10, 13, (54, 42, 38))
        ellipse(cx - 12, 376, 4, 5, (255, 255, 255))
    line(436, 346, 484, 338, 6, dark)            # raised innocent brows
    line(540, 338, 588, 346, 6, dark)
    ellipse(448, 442, 20, 13, (246, 172, 152))   # blush of denial
    ellipse(576, 442, 20, 13, (246, 172, 152))
    fluff(562, 494, 18)                          # tell-tale chin tuft
    fluff(512, 302, 26)                          # and one on the head


FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def caption():
    text = "IT WAS LIKE THAT WHEN I GOT HERE."
    scale, gap = 4, 6
    width = len(text) * (5 * scale + gap) - gap
    x0, y0 = (W - width) // 2, 946
    rect(x0 - 24, y0 - 18, x0 + width + 24, y0 + 7 * scale + 18,
         (252, 250, 244))
    for n, ch in enumerate(text):
        for r, row in enumerate(FONT[ch].split()):
            for col, bit in enumerate(row):
                if bit == "1":
                    rect(x0 + n * (5 * scale + gap) + col * scale,
                         y0 + r * scale,
                         x0 + n * (5 * scale + gap) + (col + 1) * scale,
                         y0 + (r + 1) * scale, (54, 42, 38))


def draw():
    room()
    sofa()
    dog()
    for _ in range(46):                          # stuffing in the air
        fluff(random.randint(60, 964), random.randint(120, 700),
              random.randint(12, 30))
    for _ in range(26):                          # and all over the floor
        fluff(random.randint(40, 984), random.randint(800, 972),
              random.randint(16, 38))
    fluff(150, 500, 34)
    fluff(874, 500, 34)
    fluff(512, 302, 20)      # fresh tuft lands back on the head
    caption()


def save(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(px[y * W * 3:(y + 1) * W * 3])

    def chunk(tag, data):
        body = tag + data
        return (struct.pack(">I", len(data)) + body +
                struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


def main():
    draw()
    os.makedirs("/output", exist_ok=True)
    save("/output/entry.png")
    print("Wrote /output/entry.png")


if __name__ == "__main__":
    main()
