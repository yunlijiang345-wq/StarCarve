# SPDX-License-Identifier: GPL-3.0-or-later
"""Regression tests for the portable studio. Only a temporary sandbox is written."""
import json
import tempfile
import unittest
from pathlib import Path

import run_study as study
import guard_obj as guard
import starcarve as sc


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meshes, cls.report = study.experiment()

    def test_same_number_of_faces_is_not_the_same_shape(self):
        a,b = self.meshes["control.obj"],self.meshes["pass-03.obj"]
        self.assertEqual(a.faces,b.faces)
        self.assertNotEqual(a.points,b.points)
        self.assertEqual(len(a.faces),21504)
        self.assertLess(study.volume(b),study.volume(a))
        self.assertGreaterEqual(min(r["wall_margin"] for r in self.report["measurements"]),.012)

    def test_clearance_retries(self):
        _,r=study.experiment(belly=.8,neck=.8)
        self.assertLess(r["declined"][0]["margin"],0)
        self.assertLess(r["parameters"]["strength"],r["requested_strength"])
        self.assertTrue(all(m["wall_margin"] >= .012 for m in r["measurements"]))

    def test_controls(self):
        for kwargs in [dict(neck=0),dict(strength=float("nan")),dict(passes=0),
                       dict(sides=16.5),dict(strength=2),dict(belly=.7)]:
            with self.assertRaises(ValueError):
                study.experiment(**kwargs)

    def test_lock_detection(self):
        a,b=self.meshes["pass-00.obj"],self.meshes["pass-01.obj"]
        ids=self.report["plan"]["locks"]
        self.assertTrue(guard.evaluate(a,b,"carve",ids)["passed"])
        p=list(b.points)
        p[0]=sc.add(p[0],(.0005,0.,0.))
        edited=sc.Mesh(tuple(p),b.faces)
        self.assertFalse(guard.evaluate(a,edited,"carve",ids)["passed"])
        self.assertFalse(guard.evaluate(b,edited)["passed"])
        self.assertTrue(guard.evaluate(b,edited,"deform",[2])["passed"])
        self.assertFalse(guard.evaluate(a,b)["passed"])
        self.assertTrue(guard.evaluate(a,a)["passed"])
        with self.assertRaises(ValueError):
            guard.evaluate(a,b,"carve",[0])

    def test_closed_mesh_and_control(self):
        r=self.report
        self.assertEqual(r["control"]["max_spent"],0)
        self.assertEqual(r["control"]["volume"],r["measurements"][0]["volume"])
        self.assertTrue(all(m["boundary_edges"]==0 for m in r["measurements"]))
        self.assertEqual(len(r["plan"]["locks"]),130)

    def test_readback_and_tamper(self):
        with tempfile.TemporaryDirectory() as root:
            out=Path(root)/"小样 01"
            r=study.generate(out,passes=1)
            self.assertEqual(study.verify(out)["parameters"],r["parameters"])
            self.assertTrue((out/"preview.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
            with self.assertRaises(FileExistsError):
                study.generate(out)
            with (out/"pass-01.obj").open("ab") as f:
                f.write(b"# changed\n")
            with self.assertRaises(ValueError):
                study.verify(out)
            r["sha256"]["pass-01.obj"]=study.digest(out/"pass-01.obj")
            r["measurements"][1]["triangles"]+=1
            (out/"report.json").write_text(json.dumps(r),encoding="utf-8")
            with self.assertRaises(ValueError):
                study.verify(out)


if __name__=="__main__":
    unittest.main()
