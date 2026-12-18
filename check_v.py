# SPDX-License-Identifier: GPL-3.0-or-later
"""Recalculate published summaries, not private model geometry. No third-party dependencies."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path
from statistics import mean


def expect(condition, message):
    if not condition:
        raise ValueError(message)


def check(data, root=None):
    expect(data["schema"] == "starcarve-case-05 / 1", "Schema changed")
    a,b,c=(data[k] for k in ("L11","L12","L13"))
    for group,target in zip(a["sections"], ((21.68,55.72),(11.44,56.35)),strict=True):
        pairs=group["samples"]
        expect([x[0] for x in pairs]==list(range(405,506,5)),"Unexpected height grid")
        rows=[q for h,left,right in pairs for q in (left,right)]
        expect(len(rows)==42 and all(len(x)==2 and all(0<=v<=180 for v in x) for x in rows),
               "Need 42 pairs of angles")
        vals=tuple(round(mean(x[j] for x in rows),2) for j in range(2))
        expect(vals==target,"Cheek values disagree with the published table")
        print("L11",group["edition"],"mean peak / total change (degrees)",*vals)
    moved={k:v for k,v in a['markers_moved_mm'].items() if v!=0}
    expect(len(a['markers_moved_mm'])==19 and list(moved)==['chin'] and
           round(moved['chin'],3)==.621,"Landmark counts disagree")
    parts=b["brows_and_lashes"]
    expect(len(parts)==6 and all(q["emergences"]=={"1":q["count"]} for q in parts),
           "Check the emergence histograms")
    count=sum(q["count"] for q in parts)
    gap=min(q['min_eye_gap_mm'] for q in parts)
    expect(count==1480 and math.isclose(gap,.422,abs_tol=.0005),"Lash summary changed")
    print("L12",count,"curves sampled; minimum sampled eye clearance (mm)",gap)
    stages=c["stages"]
    expect([s['step'] for s in stages]==list(range(9)),"Incomplete stage list")
    expect(re.fullmatch('[0-9a-f]{64}',a['head']) and
           all(s['head']==b['head']==a['head'] for s in stages),"Head digest mismatch")
    expect(len({s['geometry'] for s in stages[:7]})==1 and
           stages[7]['geometry']==stages[8]['geometry']!=stages[6]['geometry'],
           "Geometry changes are not confined to step 7")
    rows=c["groups"]
    expect(len(rows)==len({row["label"] for row in rows})==8,"Expected eight sections")
    for row in rows:
        expect(row["old"]-row["removed"]+row["added"]==row["final"],row["label"])
    totals=[sum(row[k] for row in rows) for k in ("old","removed","added","final")]
    expect(totals==[93080,21466,4947,76561]==[c["counts"][k] for k in ("start","removed","added","final")],
           "Totals disagree")
    expect(all(s['hair']==(totals[0] if s['step']<7 else totals[3]) for s in stages),
           "Unexpected fibre count")
    print("L13 old - removed + added = final",*totals)
    print("Head digests in the records agree.", b["head"])
    if root is not None:
        media=data["media_sha256"]
        expect(len(media)==13, "Unexpected number of pictures")
        for filename,digest in media.items():
            expect(re.fullmatch(r"[a-zA-Z0-9-]+\.(png|jpg)",filename), "Bad filename")
            path=root/filename
            expect(path.resolve().parent==root.resolve(), "Invalid media location")
            expect(hashlib.sha256(path.read_bytes()).hexdigest()==digest,filename)
        print("Verified",len(media),"public pictures")
    print("Scope: consistency of the published record. No mesh reconstruction or likeness score.")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--images",action="store_true",help="Also check the public image files")
    args=parser.parse_args()
    base=Path(__file__).resolve().parent
    try:
        check(json.loads((base/"evidence-v.json").read_text(encoding="utf-8-sig")),
              base if args.images else None)
    except (ValueError,KeyError,TypeError,IndexError,OSError) as exc:
        parser.error(str(exc))
