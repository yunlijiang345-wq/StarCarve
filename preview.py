# SPDX-License-Identifier: GPL-3.0-or-later
"""Render the four demo meshes to a PNG with one light value per triangle."""

import math
import struct
import sys
import zlib
from pathlib import Path

from starcarve import area_vector, cross, dot, read_obj, unit


def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data))


def render(mesh, width, height, aa=2):
    yaw = math.radians(-58)
    view = unit((math.cos(yaw), math.sin(yaw), 0.27))
    right = unit(cross((0, 0, 1), view))
    up = cross(view, right)
    key = unit((-0.68, 0.84, 0.55))
    rim = unit((1, 0.32, -0.35))
    w, h = aa*width, aa*height
    zoom = w*0.411
    points = [(w/2 + zoom*dot(p, right), h/2 - zoom*dot(p, up), dot(p, view))
              for p in mesh.points]
    depths = [-math.inf] * (w*h)
    image = [None] * (w*h)
    for face in mesh.faces:
        n = unit(area_vector(mesh.points, face))
        normal = dot(n, right), dot(n, up), dot(n, view)
        if normal[2] <= 0:
            continue
        light = max(0., dot(normal, key))
        edge = max(0., dot(normal, rim))
        sky = (normal[1]+1)/2
        color = (31 + 46*sky + 170*light + 78*edge,
                 42 + 54*sky + 145*light + 110*edge,
                 58 + 57*sky + 106*light + 135*edge)
        (x, y, z), (u, v, s), (a, b, c) = (points[i] for i in face)
        det = (u-x)*(b-y)-(v-y)*(a-x)
        if abs(det) < 1e-10:
            continue
        for j in range(max(0, int(min(y, v, b))), min(h, int(max(y, v, b))+1)):
            for i in range(max(0, int(min(x, u, a))), min(w, int(max(x, u, a))+1)):
                l = ((i+0.5-x)*(b-y)-(j+0.5-y)*(a-x))/det
                m = ((j+0.5-y)*(u-x)-(i+0.5-x)*(v-y))/det
                if min(l, m, 1-l-m) < -1e-9:
                    continue
                d = z + l*(s-z) + m*(c-z)
                if d > depths[j*w+i]:
                    image[j*w+i], depths[j*w+i] = color, d
    rows = []
    for y in range(height):
        row = bytearray()
        for x in range(width):
            dx = (x-width/2)/width
            dy = (y-height/2)/width
            glow = math.exp(-6*(dx*dx+dy*dy))
            shadow = math.exp(-22*dx**2-440*(dy-0.46)**2)
            bg = (16+16*glow-12*shadow, 22+21*glow-17*shadow, 32+27*glow-22*shadow)
            samples = [image[(y*aa+j)*w+x*aa+i] or bg for j in range(aa) for i in range(aa)]
            row.extend(min(255, round(sum(ch)/len(ch))) for ch in zip(*samples))
        rows.append(row)
    return rows


def main(folder):
    width, height = 388, 456
    panels = [render(read_obj(folder/f"pass-{k:02}.obj"), width, height) for k in range(4)]
    header = struct.pack(">IIBBBBB", 4*width, height, 8, 2, 0, 0, 0)
    data = b"".join(b"\0"+b"".join(row) for row in zip(*panels))
    with (folder/"preview.png").open("xb") as out:
        out.write(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR", header))
        out.write(chunk(b"IDAT", zlib.compress(data, 9))+chunk(b"IEND", b""))


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "build"))
