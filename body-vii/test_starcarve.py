# SPDX-License-Identifier: GPL-3.0-or-later
"""Geometric invariants, negative examples and a no-cut control."""

import contextlib
import io
import json
import math
import tempfile
import unittest
from pathlib import Path

import starcarve as sc


def wedge(height):
    p = tuple((x, y, height if x == 0 else 0.) for y in (-1., 1.) for x in (-.5, 0., .5))
    return sc.Mesh(p, ((0, 1, 4), (0, 4, 3), (1, 2, 5), (1, 5, 4)))


def volume(mesh):
    return sum(sc.dot(mesh.points[f[0]], sc.area_vector(mesh.points, f))
               for f in mesh.faces) / 6


class Geometry(unittest.TestCase):
    stroke = sc.Stroke(.55, .04)

    def test_signed_angles(self):
        for h in (.25, -.25):
            m = wedge(h)
            bends = list(sc.bends(m, *sc.topology(m)))
            actual = sum(theta for _, _, theta, _, _ in bends)
            self.assertAlmostEqual(actual, 2*math.atan(h/.5))

    def test_plane_is_unchanged(self):
        out = sc.carve(sc.prepare(wedge(0.), .1), self.stroke)
        self.assertEqual(max(out.spent), 0.)
        self.assertTrue(all(p[2] == 0. for p in out.mesh.points))

    def test_peak_loses_height(self):
        m = wedge(.25)
        out = sc.carve(sc.prepare(m, .1), self.stroke)
        self.assertLess(max(p[2] for p in out.mesh.points), .25)
        self.assertAlmostEqual(max(out.spent), .04)

    def test_valley_floor_and_shoulders(self):
        m = wedge(-.25)
        before, mid = sc.split(sc.prepare(m, .1), sc.topology(m)[1])
        out = sc.carve(sc.prepare(m, .1), self.stroke)
        for i in (1, 4, mid[1, 4]):
            self.assertEqual(out.mesh.points[i], before.mesh.points[i])
        self.assertGreater(max(out.spent), 0.)
        self.assertEqual(min(p[2] for p in out.mesh.points), -.25)
        for a, b in zip(before.mesh.points, out.mesh.points):
            self.assertLessEqual(b[2], a[2])

    def test_split_only_control(self):
        original = sc.prepare(sc.demo(), 0.)
        out = original
        for _ in range(3):
            out = sc.carve(out, self.stroke)
        self.assertEqual(len(out.mesh.faces), 64*len(original.mesh.faces))
        self.assertAlmostEqual(volume(out.mesh), volume(original.mesh), places=9)
        for metric in ("bend_energy", "length_over_15_deg"):
            self.assertAlmostEqual(sc.measure(original)[metric], sc.measure(out)[metric], places=5)

    def test_budget_and_lock_inheritance(self):
        m = wedge(.25)
        stock = sc.prepare(m, .01, (0, 1))
        for _ in range(3):
            stock = sc.carve(stock, self.stroke)
            self.assertEqual(m.points[:2], stock.mesh.points[:2])
            self.assertTrue(all(0 <= s <= b+1e-12 for s, b in zip(stock.spent, stock.limit)))
        self.assertTrue(any(s > 0 for s in stock.spent))
        self.assertGreater(sum(x == 0 for x in stock.limit), 2)

    def test_demo(self):
        plan = json.loads(Path(sc.__file__).with_name("demo.json").read_text())
        m = sc.demo()
        stock = sc.prepare(m, plan["budget"], (i-1 for i in plan["locks"]))
        for row in plan["passes"]:
            out = sc.carve(stock, sc.Stroke(**row))
            self.assertLess(volume(out.mesh), volume(stock.mesh))
            metrics = sc.measure(out)
            self.assertEqual(metrics["boundary_edges"], 0)
            self.assertLess(metrics["bend_energy"], sc.measure(stock)["bend_energy"])
            self.assertLess(metrics["length_over_15_deg"], sc.measure(stock)["length_over_15_deg"])
            for i in plan["locks"]:
                self.assertEqual(m.points[i-1], out.mesh.points[i-1])
            for j, tri in enumerate(out.mesh.faces):
                parent = sc.area_vector(stock.mesh.points, stock.mesh.faces[j//4])
                current = sc.area_vector(out.mesh.points, tri)
                self.assertGreater(sc.dot(current, parent), 0.)
            stock = out
        self.assertEqual(len(stock.mesh.faces), 9216)
        self.assertAlmostEqual(metrics["length_over_15_deg"], 24.383448, places=4)

    def test_scaling(self):
        m = wedge(.25)
        large = sc.Mesh(tuple(sc.scale(p, 10) for p in m.points), m.faces)
        a = sc.carve(sc.prepare(m, .1), self.stroke)
        b = sc.carve(sc.prepare(large, 1.), sc.Stroke(5.5, .4))
        for u, v in zip(a.mesh.points, b.mesh.points):
            self.assertLess(math.dist(sc.scale(u, 10), v), 1e-10)

    def test_invalid_geometry(self):
        p = wedge(.25).points
        for faces in (((0, 1, 2), (0, 1, 3), (3, 4, 5)),
                      ((0, 1, 4), (4, 2, 3), (3, 2, 5)),
                      ((0, 1, 2), (0, 2, 1), (3, 4, 5)),
                      ((0, 1, 4), (1, 0, 2), (0, 1, 3), (3, 4, 5))):
            with self.assertRaises(ValueError):
                sc.topology(sc.Mesh(p, faces))
        with self.assertRaises(ValueError):
            sc.topology(sc.Mesh(((0, 0, 0), (1, 0, 0), (2, 0, 0)), ((0, 1, 2),)))

    def test_invalid_plan(self):
        for args in ((0., .1), (.2, -.1), (math.nan, 1.), (1., 2., 150.)):
            with self.assertRaises(ValueError):
                sc.Stroke(*args)
        with self.assertRaises(ValueError):
            sc.prepare(sc.demo(), .2, [-1])
        with self.assertRaises(ValueError):
            sc.run(sc.demo(), {"budget": 1, "locks": [],
                               "passes": [{"reach": 1, "depth": 1}]*6}, Path("unused"))

    def test_obj_roundtrip_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            folder = Path(temp)/"run"
            plan = {"budget": .1, "locks": [1], "passes": [{"reach": .55, "depth": .04}]}
            report = sc.run(wedge(.25), plan, folder)
            self.assertEqual(json.loads((folder/"report.json").read_text()), report)
            self.assertEqual(sc.read_obj(folder/"pass-00.obj"), wedge(.25))
            text = (folder/"pass-01.obj").read_text()
            self.assertIn("s off", text)
            self.assertNotIn("vn ", text)
            with self.assertRaises(FileExistsError):
                sc.run(wedge(.25), plan, folder)


if __name__ == "__main__":
    unittest.main()
