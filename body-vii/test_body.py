# SPDX-License-Identifier: GPL-3.0-or-later
import math, tempfile, unittest, json
from pathlib import Path
import body as b
from starcarve import Mesh

def box(dx=0):
    p=tuple((dx+x,y,z) for z in (0,2) for x,y in ((0,0),(2,0),(2,1),(0,1)))
    f=[(0,2,1),(0,3,2),(4,5,6),(4,6,7)]
    for i in range(4):
        j=(i+1)%4
        f.extend([(i,j,i+4),(j,j+4,i+4)])
    return Mesh(p,tuple(f))

class Ruler(unittest.TestCase):
    def test_rect(self):
        self.assertEqual(b.inspect_mesh(box()),0)
        r=b.stats(b.raw_cut(box(),1)[0])
        self.assertEqual((r['width'],r['depth'],r['surface'],r['tape']),(2,1,6,6))
        self.assertEqual(len(r['support']),24)
        self.assertAlmostEqual(r['support'][18],1)
    def test_two(self):
        a,c=box(),box(5)
        m=Mesh(a.points+c.points,a.faces+tuple(tuple(i+8 for i in t) for t in c.faces))
        self.assertEqual([b.stats(x)['width'] for x in b.raw_cut(m,.5)],[2,2])
    def test_open(self):
        x=box()
        with self.assertRaises(ValueError): b.raw_cut(Mesh(x.points,x.faces[:-1]),1)
    def test_concave(self):
        d=b.stats([(0,0),(1,1),(2,0),(2,2),(0,2)])
        self.assertLess(d['tape'],d['surface'])
    def test_follow(self):
        a=box()
        new=Mesh(tuple((x,y,z+17) for x,y,z in a.points),a.faces)
        self.assertEqual(b.track(a,new,.5),(17.5,0))
        with self.assertRaises(ValueError): b.track(a,b.sample(),1)
    def test_report(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'check'
            r=b.write_report(b.sample(),root,[220,420,550])
            self.assertEqual(len(r),3)
            self.assertEqual(json.loads((root/'curves.json').read_text())['boundary'],0)
            with self.assertRaises(FileExistsError): b.write_report(b.sample(),root,[220])
    def test_invalid(self):
        with self.assertRaises(ValueError): b.inspect_mesh(Mesh(box().points,((0,1,-1),)))
        with self.assertRaises(ValueError): b.inspect_mesh(Mesh(box().points,box().faces*2))
if __name__=='__main__':unittest.main()