# SPDX-License-Identifier: GPL-3.0-or-later
"""StarCarve | finite, measured facet carving on oriented triangle meshes."""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

__version__ = "0.1.0"
MAX_FACES = 250_000
Vec = tuple[float, float, float]
Tri = tuple[int, int, int]


def add(a, b):
    return a[0]+b[0], a[1]+b[1], a[2]+b[2]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1], a[2]-b[2]


def scale(v, k):
    return v[0]*k, v[1]*k, v[2]*k


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w-z*v, z*u-x*w, x*v-y*u


def length(v):
    return math.sqrt(dot(v, v))


def unit(v):
    d = length(v)
    if not math.isfinite(d) or d == 0:
        raise ValueError("Undefined direction. Check coordinates and zero-area faces.")
    return scale(v, 1/d)


def area_vector(points, tri):
    a, b, c = (points[i] for i in tri)
    return cross(sub(b, a), sub(c, a))


@dataclass(frozen=True)
class Mesh:
    points: tuple[Vec, ...]
    faces: tuple[Tri, ...]


@dataclass(frozen=True)
class Stock:
    mesh: Mesh
    # Budgets and expenditure travel with the material through each split.
    limit: tuple[float, ...]
    spent: tuple[float, ...]


@dataclass(frozen=True)
class Stroke:
    reach: float
    depth: float
    min_degrees: float = 1.0
    shoulder: float = 1.0

    def __post_init__(self):
        values = self.reach, self.depth, self.min_degrees, self.shoulder
        if any(type(v) not in (int, float) or not math.isfinite(v) for v in values):
            raise ValueError("Stroke values must be finite numbers.")
        if min(self.reach, self.depth) <= 0 or not 0 <= self.min_degrees < 150:
            raise ValueError("Use positive reach/depth and an angle in [0, 150).")
        if not 0 <= self.shoulder <= 2:
            raise ValueError("Shoulder gain must be between 0 and 2.")


def topology(mesh):
    """Collect oriented halfedges and verify a single face fan per vertex."""
    p = mesh.points
    if len(p) > 3*len(mesh.faces):
        raise ValueError("Remove unused vertices.")
    if not mesh.faces or len(mesh.faces) > MAX_FACES:
        raise ValueError(f"Expected 1 to {MAX_FACES} triangles.")
    if any(len(v) != 3 or not all(map(math.isfinite, v)) for v in p):
        raise ValueError("Expected finite 3D coordinates.")
    normals, edges = [], {}
    links = [defaultdict(list) for _ in p]
    seen = set()
    for index, f in enumerate(mesh.faces):
        if len(f) != 3 or len(set(f)) != 3 or any(i < 0 or i >= len(p) for i in f):
            raise ValueError(f"Invalid triangle {index+1}.")
        key = tuple(sorted(f))
        if key in seen:
            raise ValueError("Duplicate triangle.")
        seen.add(key)
        normals.append(unit(area_vector(p, f)))
        for a, b, c in (f, (f[1], f[2], f[0]), (f[2], f[0], f[1])):
            links[a][b].append(c)
            links[a][c].append(b)
            pair = edges.setdefault((min(a, b), max(a, b)), [])
            if len(pair) >= 2 or (pair and pair[0][0] == a):
                raise ValueError("Non-manifold edge or inconsistent winding.")
            pair.append((a, b, index))
    for graph in links:
        if not graph:
            raise ValueError("Remove unused vertices.")
        reached, todo = set(), [next(iter(graph))]
        while todo:
            i = todo.pop()
            if i not in reached:
                reached.add(i)
                todo.extend(graph[i])
        if len(reached) != len(graph):
            raise ValueError("Non-manifold vertex.")
    return normals, edges


def prepare(mesh, budget, lock=()):
    """Assign total travel in mesh units. Python indices are zero-based."""
    topology(mesh)
    n = len(mesh.points)
    if type(budget) not in (int, float) or not math.isfinite(budget) or budget < 0:
        raise ValueError("Budget must be a finite nonnegative distance.")
    limits = [float(budget)] * n
    for i in lock:
        if type(i) is not int or not 0 <= i < n:
            raise ValueError("Lock index outside input mesh.")
        limits[i] = 0.0
    return Stock(mesh, tuple(limits), (0.0,) * n)


def bends(mesh, normals, edges):
    for pair in edges.values():
        if len(pair) == 2:
            a, b, i = pair[0]
            j = pair[1][2]
            axis = unit(sub(mesh.points[b], mesh.points[a]))
            u, v = normals[i], normals[j]
            theta = math.atan2(dot(cross(u, v), axis), dot(u, v))
            yield a, b, theta, u, v


def split(stock, edges):
    """Split each shared edge exactly once on the previous, uncut facet."""
    p = list(stock.mesh.points)
    limits, spent = list(stock.limit), list(stock.spent)
    mid = {}
    for a, b in edges:
        mid[a, b] = mid[b, a] = len(p)
        p.append(scale(add(p[a], p[b]), 0.5))
        limits.append((limits[a]+limits[b])/2)
        spent.append((spent[a]+spent[b])/2)
    faces = []
    for a, b, c in stock.mesh.faces:
        d, e, f = mid[a, b], mid[b, c], mid[c, a]
        faces.extend(((a, d, f), (b, e, d), (c, f, e), (d, e, f)))
    return Stock(Mesh(tuple(p), tuple(faces)), tuple(limits), tuple(spent)), mid


def tool_axes(mesh, normals):
    """Angle-weighted tool directions only. Never exported as display normals."""
    p = mesh.points
    axes = [(0., 0., 0.)] * len(p)
    neighbors = [set() for _ in p]
    for k, face in enumerate(mesh.faces):
        n = normals[k//4]
        for i in range(3):
            a, b, c = face[i], face[i-2], face[i-1]
            neighbors[a].update((b, c))
            u, v = sub(p[b], p[a]), sub(p[c], p[a])
            angle = math.atan2(length(cross(u, v)), dot(u, v))
            axes[a] = add(axes[a], scale(n, angle))
    axes = [unit(x) if length(x) > 1e-10 else (0., 0., 0.) for x in axes]
    for k, face in enumerate(mesh.faces):
        for i in face:
            if dot(axes[i], normals[k//4]) <= 0.1:
                axes[i] = (0., 0., 0.)
    return axes, neighbors


def footprint(points, neighbors, a, b, middle, reach):
    """Flood along connected samples inside a capsule around a finite edge."""
    edge = sub(points[b], points[a])
    size = length(edge)
    direction = unit(edge)
    todo, visited = [a, middle, b], set()
    while todo:
        i = todo.pop()
        if i in visited:
            continue
        visited.add(i)
        delta = sub(points[i], points[a])
        along = dot(delta, direction)
        near = max(0., min(size, along))
        t = length(sub(delta, scale(direction, near))) / reach
        if t >= 1:
            continue
        # Fraction of a blade diameter covered by this edge. Two collinear
        # half-edges then contribute half each at their common endpoint.
        cover = (min(size, along+reach)-max(0., along-reach))/(2*reach)
        yield i, t, max(0., cover)
        todo.extend(neighbors[i] - visited)


def carve(stock, stroke):
    """Remeasure, insert planar samples, then remove material in a bounded pass."""
    mesh = stock.mesh
    if 4*len(mesh.faces) > MAX_FACES:
        raise ValueError("Face budget exceeded. Use fewer passes or a smaller mesh.")
    normals, edges = topology(mesh)
    refined, mid = split(stock, edges)
    p, faces = refined.mesh.points, refined.mesh.faces
    axes, neighbors = tool_axes(refined.mesh, normals)
    demand = [0.] * len(p)
    max_cap = max(refined.limit) or 1.0
    for a, b, theta, u, v in bends(mesh, normals, edges):
        degrees = abs(math.degrees(theta))
        if degrees < max(stroke.min_degrees, 1e-7) or degrees >= 150:
            continue
        if refined.limit[a] == refined.limit[b] == 0:
            continue
        bisector = unit(add(u, v))
        slope = math.tan(abs(theta)/2)
        for i, t, cover in footprint(p, neighbors, a, b, mid[a, b], stroke.reach):
            if dot(axes[i], bisector) <= 0.25:
                continue
            # An isolated crest loses most at t=0. A groove resists cutting
            # at its center and contributes removal only at its shoulders.
            shape = (1-t)**2 * (0.5 if theta > 0 else stroke.shoulder*t - 0.4*(1-t))
            demand[i] += stroke.reach * slope * cover * shape
    cuts = [min(max(0., d)*cap/max_cap, stroke.depth*cap/max_cap, max(0., cap-used))
            for i, (d, cap, used) in enumerate(zip(demand, refined.limit, refined.spent))]
    # Local trust region. Back off all three samples of any endangered facet.
    for _ in range(20):
        out = tuple(sub(v, scale(axes[i], cuts[i])) if cuts[i] else v
                    for i, v in enumerate(p))
        risky = set()
        for k, face in enumerate(faces):
            before = area_vector(p, face)
            after = area_vector(out, face)
            if dot(after, normals[k//4]) < max(0.5*length(after), 0.1*length(before)):
                risky.update(face)
        if not risky:
            return Stock(Mesh(out, faces), refined.limit,
                         tuple(x+y for x, y in zip(refined.spent, cuts)))
        for i in risky:
            cuts[i] *= 0.5
    raise ValueError("Unsafe cut. Reduce depth or reach.")


def measure(stock):
    mesh = stock.mesh
    normals, edges = topology(mesh)
    sharp, energy, largest = 0., 0., 0.
    for a, b, theta, _, _ in bends(mesh, normals, edges):
        distance = length(sub(mesh.points[a], mesh.points[b]))
        angle = abs(math.degrees(theta))
        largest = max(largest, angle)
        if angle > 15:
            sharp += distance
        energy += distance * angle**2
    return {
        "vertices": len(mesh.points),
        "triangles": len(mesh.faces),
        "boundary_edges": sum(len(e) == 1 for e in edges.values()),
        "max_spent": round(max(stock.spent), 9),
        "max_bend_deg": round(largest, 6),
        "length_over_15_deg": round(sharp, 6),
        "bend_energy": round(energy, 6),
    }


def demo():
    """An original eight-sided study of a convex body and a recessed collar."""
    rings = [(0.59, -1.15), (0.59, -0.99), (0.49, -0.90), (0.91, -0.52),
             (1.05, 0.06), (0.90, 0.48), (0.50, 0.80), (0.43, 1.01),
             (0.57, 1.14)]
    count = 8
    p, f = [], []
    for k, (radius, z) in enumerate(rings):
        for j in range(count):
            angle = math.tau * j / count
            p.append((radius*math.cos(angle), radius*math.sin(angle), z))
        if k:
            for j in range(count):
                a = (k-1)*count+j
                b = (k-1)*count+(j+1) % count
                f.extend(((a, b, b+count), (a, b+count, a+count)))
    top = len(p) - count
    p.extend(((0., 0., rings[0][1]), (0., 0., rings[-1][1])))
    for j in range(count):
        nxt = (j+1) % count
        f.extend(((len(p)-2, nxt, j), (len(p)-1, top+j, top+nxt)))
    return Mesh(tuple(p), tuple(f))


def read_obj(path):
    """Geometry only. Positive absolute OBJ indices. Ignore appearance data."""
    p, f = [], []
    for number, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        words = raw.partition("#")[0].split()
        if not words:
            continue
        kind, *fields = words
        if kind == "v" and len(fields) == 3:
            p.append(tuple(map(float, fields)))
        elif kind == "f" and len(fields) == 3:
            f.append(tuple(int(x.split("/")[0])-1 for x in fields))
        elif kind not in ("o", "g", "s", "vn", "vt", "mtllib", "usemtl"):
            raise ValueError(f"OBJ line {number} requires XYZ vertices and triangles.")
    return Mesh(tuple(p), tuple(f))


def write_obj(mesh, path):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write(f"# StarCarve {__version__}\ns off\n")
        for x, y, z in mesh.points:
            out.write(f"v {x} {y} {z}\n")
        for a, b, c in mesh.faces:
            out.write(f"f {a+1} {b+1} {c+1}\n")


def run(mesh, plan, folder):
    if not isinstance(plan, dict) or set(plan) != {"budget", "locks", "passes"}:
        raise ValueError("Plan requires exactly budget, locks and passes.")
    if not isinstance(plan["locks"], list) or any(type(i) is not int for i in plan["locks"]):
        raise ValueError("Provide a list of one-based integer vertex IDs.")
    if not isinstance(plan["passes"], list) or not 1 <= len(plan["passes"]) <= 6:
        raise ValueError("Choose between one and six passes.")
    strokes = [Stroke(**row) for row in plan["passes"]]
    if len(mesh.faces)*4**len(strokes) > MAX_FACES:
        raise ValueError("Plan exceeds the triangle limit.")
    locks = [i-1 for i in plan["locks"]]
    stock = prepare(mesh, plan["budget"], locks)
    folder.mkdir(parents=True, exist_ok=False)
    history = []
    for number in range(len(strokes)+1):
        if number:
            stock = carve(stock, strokes[number-1])
        if any(mesh.points[i] != stock.mesh.points[i] for i in locks):
            raise RuntimeError("Locked landmark moved.")
        row = measure(stock)
        row["pass"] = number
        if history and row["bend_energy"] > history[-1]["bend_energy"] + 1e-6:
            print("Warning: bend energy rose. Review the cut before using this mesh.")
        history.append(row)
        write_obj(stock.mesh, folder / f"pass-{number:02}.obj")
        print(f"{number:02}   {row['triangles']:6} triangles   "
              f"travel {row['max_spent']:.6f}   bend energy {row['bend_energy']:.2f}")
    report = {"version": __version__, "plan": plan, "measurements": history}
    (folder / "report.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Oriented, triangulated OBJ")
    parser.add_argument("--plan", type=Path, help="JSON cut plan. Required for custom OBJ")
    parser.add_argument("--out", type=Path, default=Path("build"), help="New output directory")
    args = parser.parse_args()
    if args.input and not args.plan:
        parser.error("Specify --plan for your mesh. Distances and landmarks are asset-specific.")
    try:
        mesh = read_obj(args.input) if args.input else demo()
        config = args.plan or Path(__file__).with_name("demo.json")
        run(mesh, json.loads(config.read_text(encoding="utf-8-sig")), args.out)
    except (ValueError, TypeError, OSError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
