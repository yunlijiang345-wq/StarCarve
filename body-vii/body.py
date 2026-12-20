# SPDX-License-Identifier: GPL-3.0-or-later
"""群星琢石 · 平行截面量尺。OBJ 的 Z 向上，-Y 向前，单位由输入决定。"""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
import starcarve as sc

def hull(points):
    def side(seq):
        rim = []
        for x,y in seq:
            while len(rim) > 1:
                (a,b),(c,d) = rim[-2:]
                if (c-a)*(y-b) > (d-b)*(x-a):
                    break
                rim.pop()
            rim.append((x,y))
        return rim[:-1]
    xy = sorted(set(points))
    return side(xy) + side(reversed(xy))

def perimeter(xy):
    return sum(math.dist(a,b) for a,b in zip(xy,xy[1:]+xy[:1]))

def inspect_mesh(mesh):
    if not mesh.faces or not all(math.isfinite(n) for pt in mesh.points for n in pt):
        raise ValueError("缺面或坐标异常")
    edges = {}
    for f in mesh.faces:
        if len(set(f)) != 3 or min(f)<0 or max(f)>=len(mesh.points):
            raise ValueError("OBJ 只接受从 1 开始的正索引三角面")
        if not sc.length(sc.area_vector(mesh.points,f)):
            raise ValueError("零面积三角面")
        for i,j in zip(f,f[1:]+f[:1]):
            key = min(i,j),max(i,j)
            if key in edges and edges[key] != (j,i):
                raise ValueError("面方向不统一或一边多于两面")
            edges[key] = (i,j) if key not in edges else None
    return sum(v is not None for v in edges.values())

def raw_cut(mesh,z,faces=None):
    # Half-open convention. Keep the edge identity for remeasurement.
    p=mesh.points
    links=defaultdict(list)
    points={}
    for face in mesh.faces if faces is None else faces:
        ring=[]
        for a,b in zip(face,face[1:]+face[:1]):
            if (p[a][2]>z)==(p[b][2]>z):
                continue
            i,j=sorted((a,b))
            edge=i,j
            if edge not in points:
                t=(z-p[i][2])/(p[j][2]-p[i][2])
                points[edge]=tuple(x+(y-x)*t for x,y in zip(p[i][:2],p[j][:2]))+(t,)
            ring.append(edge)
        if ring:
            a,b=ring
            links[a].append(b)
            links[b].append(a)
    if any(len(v)!=2 for v in links.values()):
        raise ValueError(f"高度 {z:g} 处有开口。请检查接缝或改换高度")
    curves=[]
    while links:
        e=first=next(iter(links))
        ring=[]
        while e in links:
            x,y,t=points[e]
            ring.append((x,y,*e,t))
            peers=links.pop(e)
            e=next((k for k in peers if k in links),None)
        if first not in peers:
            raise ValueError("轮廓不闭合")
        if len(set(a[:2] for a in ring))>2:
            curves.append(ring)
    return sorted(curves,key=lambda c:min(a[0] for a in c))

def stats(curve):
    xy=[p[:2] for p in curve]
    xs,ys=zip(*xy)
    support=[max(x*math.cos(math.radians(d))-y*math.sin(math.radians(d))
                 for x,y in xy) for d in range(0,360,15)]
    return dict(width=max(xs)-min(xs),depth=max(ys)-min(ys),surface=perimeter(xy),
                tape=perimeter(hull(xy)),support=support,xy=xy)

def track(original,updated,z,index=0):
    if original.faces!=updated.faces or len(original.points)!=len(updated.points):
        raise ValueError("追踪要求点序和三角面对应")
    ring=raw_cut(original,z)[index]
    heights=[]
    for point in (min(ring),max(ring)):
        x,y,i,j,t=point
        h=updated.points[i][2]
        heights.append(h+(updated.points[j][2]-h)*t)
    return sum(heights)/2,abs(heights[1]-heights[0])

def sample():
    # A closed dress form in millimetres, no character data.
    profiles=[(0,130,95),(55,159,108),(120,160,114),(220,115,88),
              (280,102,82),(405,137,102),(485,163,108),(540,187,86),
              (580,141,74),(620,58,48),(690,44,38)]
    points=[]; faces=[]; n=32
    for k,(z,a,b) in enumerate(profiles):
        for i in range(n):
            t=2*math.pi*i/n
            points.append((a*math.cos(t),b*math.sin(t),z))
            if k:
                v=(k-1)*n+i
                w=(k-1)*n+(i+1)%n
                faces.extend([(v,w,w+n),(v,w+n,v+n)])
    j=len(points)-n
    for i in range(1,n-1):
        faces.extend([(0,i+1,i),(j,j+i,j+i+1)])
    return sc.Mesh(tuple(points),tuple(faces))

def write_report(mesh,out,levels):
    boundary=inspect_mesh(mesh)
    if not levels or len(levels)>256 or not all(math.isfinite(v) for v in levels):
        raise ValueError("需提供 1 至 256 个有限高度")
    rows=[]
    low=min(p[2] for p in mesh.points)
    high=max(p[2] for p in mesh.points)
    if min(levels)<=low or max(levels)>=high:
        raise ValueError(f"截面必须在 {low:g} 与 {high:g} 之间，不取端点")
    for z in levels:
        for n,ring in enumerate(raw_cut(mesh,z),1):
            rows.append(dict(z=z,part=n,**stats(ring)))
    if not rows:
        raise ValueError("指定位置没有闭合截面")
    out.mkdir(parents=True,exist_ok=False)
    with (out/'sections.csv').open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(['Z','轮廓序号','宽','厚','贴面周长','凸包估围']+[f'{d}°' for d in range(0,360,15)])
        for r in rows:
            wr.writerow([r[k] for k in ('z','part','width','depth','surface','tape')]+r['support'])
    data=json.dumps(dict(boundary=boundary,rows=rows),allow_nan=False)
    (out/'curves.json').write_text(data,encoding='utf8')
    template=Path(__file__).with_name('plot.html').read_text(encoding='utf8')
    (out/'index.html').write_text(template.replace('/*DATA*/null',data),encoding='utf8')
    return rows

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--obj',type=Path)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--levels',type=float,nargs='+')
    parser.add_argument('--count',type=int,default=18)
    args=parser.parse_args()
    if not 1<=args.count<=256:
        parser.error('count 范围 1 至 256')
    try:
        mesh=sc.read_obj(args.obj) if args.obj else sample()
        low=min(p[2] for p in mesh.points); high=max(p[2] for p in mesh.points)
        levels=args.levels or [low+(high-low)*(i+.5)/args.count for i in range(args.count)]
        rows=write_report(mesh,args.out,levels)
        if not args.obj:
            sc.write_obj(mesh,args.out/'form.obj')
        print(len(rows),'contours',args.out/'index.html')
    except (ValueError,OSError,OverflowError) as err:
        parser.error(str(err))
if __name__=='__main__':
    main()