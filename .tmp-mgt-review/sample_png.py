#!/usr/bin/env python3
"""Sample PNG pixels. Usage: sample_png.py file.png x,y [x,y ...]"""
import struct, sys, zlib

def read_png(path):
    data = open(path, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos = 8
    w = h = None
    raw = b""
    color = None
    while pos < len(data):
        n = struct.unpack(">I", data[pos:pos+4])[0]
        tag = data[pos+4:pos+8]
        chunk = data[pos+8:pos+8+n]
        pos += 12 + n
        if tag == b"IHDR":
            w, h, bit, color, comp, filt, inter = struct.unpack(">IIBBBBB", chunk)
            if bit != 8 or inter != 0:
                raise SystemExit(f"unsupported png bit={bit} inter={inter}")
        elif tag == b"IDAT":
            raw += chunk
        elif tag == b"IEND":
            break
    rows = zlib.decompress(raw)
    bpp = {2: 3, 6: 4, 0: 1, 4: 2}[color]
    stride = w * bpp
    out = []
    i = 0
    prev = bytearray(stride)
    for y in range(h):
        f = rows[i]
        i += 1
        row = bytearray(rows[i:i+stride])
        i += stride
        if f == 1:
            for x in range(stride):
                row[x] = (row[x] + (row[x-bpp] if x >= bpp else 0)) & 255
        elif f == 2:
            for x in range(stride):
                row[x] = (row[x] + prev[x]) & 255
        elif f == 3:
            for x in range(stride):
                a = row[x-bpp] if x >= bpp else 0
                row[x] = (row[x] + ((a + prev[x]) // 2)) & 255
        elif f == 4:
            def paeth(a, b, c):
                p = a + b - c
                pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
                return a if pa <= pb and pa <= pc else (b if pb <= pc else c)
            for x in range(stride):
                a = row[x-bpp] if x >= bpp else 0
                b = prev[x]
                c = prev[x-bpp] if x >= bpp else 0
                row[x] = (row[x] + paeth(a, b, c)) & 255
        elif f != 0:
            raise SystemExit(f"bad filter {f}")
        out.append(bytes(row))
        prev = row
    return w, h, bpp, out

def pix(rows, bpp, x, y):
    row = rows[y]
    i = x * bpp
    if bpp >= 3:
        return tuple(row[i:i+3])
    v = row[i]
    return (v, v, v)

if __name__ == "__main__":
    path = sys.argv[1]
    w, h, bpp, rows = read_png(path)
    print(f"{w}x{h} bpp={bpp}")
    for spec in sys.argv[2:]:
        x, y = map(int, spec.split(","))
        print(spec, pix(rows, bpp, x, y))
