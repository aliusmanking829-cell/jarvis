# -*- coding: utf-8 -*-
"""
make_icons.py - makes icon-192.png and icon-512.png (Hello Jarvis logo)
Run:  python make_icons.py
"""
import math
import os
import struct
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = (6, 20, 40)


def sample(x, y):
    r = math.hypot(x, y)
    if r > 0.98:
        return None
    col = NAVY
    if 0.84 <= r <= 0.94:
        col = (0, 229, 255)
    elif 0.70 <= r <= 0.76:
        col = (10, 130, 220)
    in_j = False
    if 0.10 <= x <= 0.28 and -0.50 <= y <= 0.28:
        in_j = True
    if -0.18 <= x <= 0.28 and -0.50 <= y <= -0.34:
        in_j = True
    d = math.hypot(x + 0.05, y - 0.28)
    if y >= 0.28 and 0.15 <= d <= 0.33:
        in_j = True
    if in_j:
        col = (235, 250, 255)
    return col


def render(n, ss):
    rows = []
    for py in range(n):
        row = []
        for px in range(n):
            rs = gs = bs = 0
            for sy in range(ss):
                for sx in range(ss):
                    x = ((px + (sx + 0.5) / ss) / n) * 2 - 1
                    y = ((py + (sy + 0.5) / ss) / n) * 2 - 1
                    c = sample(x / 0.8, y / 0.8) or NAVY
                    rs += c[0]
                    gs += c[1]
                    bs += c[2]
            k = ss * ss
            row.append((rs // k, gs // k, bs // k))
        rows.append(row)
    return rows


def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def write_png(path, n, ss):
    rows = render(n, ss)
    raw = bytearray()
    for row in rows:
        raw.append(0)
        for r, g, b in row:
            raw += bytes((r, g, b))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    print("Saved", path)


if __name__ == "__main__":
    write_png(os.path.join(HERE, "icon-192.png"), 192, 3)
    write_png(os.path.join(HERE, "icon-512.png"), 512, 2)