# SPDX-License-Identifier: GPL-3.0-or-later
"""Compare triangle OBJ geometry exported in a common coordinate system. Read-only."""
import argparse
import hashlib
import json
import math
import struct
import sys
from pathlib import Path

import starcarve as sc


def signature(mesh):
    sc.topology(mesh)
    coords, faces = hashlib.sha256(), hashlib.sha256()
    for p in mesh.points:
        coords.update(struct.pack("<3d", *p))
    for face in mesh.faces:
        faces.update(struct.pack("<3I", *face))
    return {"points": len(mesh.points), "triangles": len(mesh.faces),
            "position_f64": coords.hexdigest(), "topology": faces.hexdigest()}


def evaluate(before, after, mode="fixed", locks=(), tolerance=0.):
    if mode not in ("fixed","deform","carve") or not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("Choose a valid mode and a nonnegative finite tolerance.")
    if mode != "fixed" and not locks:
        raise ValueError("Supply at least one one-based lock for an editable part.")
    if any(type(i) is not int or not 1 <= i <= len(before.points) for i in locks):
        raise ValueError("Lock is not a one-based input vertex number.")
    a, b = signature(before), signature(after)
    same = before.faces == after.faces and len(before.points)==len(after.points)
    if mode == "carve":
        # Only StarCarve preserves the old index prefix and performs these splits.
        expected = sc.prepare(before, 0.)
        while len(expected.mesh.faces) < len(after.faces):
            if len(expected.mesh.faces)*4 > len(after.faces):
                break
            _, edges = sc.topology(expected.mesh)
            expected, _ = sc.split(expected, edges)
        match = expected.mesh.faces == after.faces and len(expected.mesh.points)==len(after.points)
    else:
        match = same
    ids = range(1,len(before.points)+1) if mode=="fixed" else sorted(set(locks))
    result = dict(mode=mode, reference=a, candidate=b, topology_as_expected=match, tolerance=tolerance,
                  checked=0, moved=None, largest_distance=None, passed=False)
    if not match:
        return result
    moved, maximum = 0, 0.
    for i in ids:
        d=math.dist(before.points[i-1], after.points[i-1])
        if not math.isfinite(d):
            raise ValueError("Distance overflow.")
        moved += int(d>tolerance)
        maximum=max(d, maximum)
    result.update(checked=len(ids), moved=moved, largest_distance=maximum, passed=(moved==0))
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference",type=Path)
    parser.add_argument("candidate",type=Path)
    parser.add_argument("--mode",choices=("fixed","deform","carve"),default="fixed")
    parser.add_argument("--plan",type=Path, help="JSON with locks, or a report with plan.locks")
    parser.add_argument("--tolerance",type=float,default=0., help="Input model units")
    args=parser.parse_args()
    try:
        ids=[]
        if args.plan:
            raw=json.loads(args.plan.read_text(encoding="utf-8-sig"))
            ids=raw.get("plan",raw)["locks"]
            if not isinstance(ids,list):
                raise ValueError("Expected a list of locks.")
        report=evaluate(sc.read_obj(args.reference),sc.read_obj(args.candidate),
                        args.mode,ids,args.tolerance)
        print(json.dumps(report,indent=2,allow_nan=False))
        return 0 if report["passed"] else 1
    except (KeyError, ValueError, OSError, IndexError, AttributeError, TypeError, ArithmeticError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
