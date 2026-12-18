
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from trail_notebook.core import DEMO, analyze, grafico_svg, route_stats
from trail_notebook.web import I18N, PAGE, handle

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_route_math(self):
        rep = analyze(DEMO)
        main = rep["main"]
        self.assertEqual(main["name"], "Serra Azul Loop")
        self.assertEqual(main["gain_m"], 1270.0)
        self.assertEqual(main["loss_m"], 1070.0)
        self.assertEqual(main["highest_m"], 1750.0)
        self.assertGreater(main["difficulty"], 5)
        self.assertLessEqual(main["difficulty"], 10)

    def test_gear_and_essentials(self):
        rep = analyze(DEMO)
        self.assertEqual(rep["gear_kg"], 2.05)
        self.assertEqual((rep["essentials_packed"], rep["essentials_total"]), (4, 5))
        self.assertEqual(rep["missing"], ["rain jacket"])

    def test_flat_route_is_easy(self):
        flat = route_stats({"name": "flat", "distance_km": 5, "profile": [100, 100, 100]})
        self.assertEqual(flat["gain_m"], 0)
        self.assertLess(flat["difficulty"], 2)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#fb923c", grafico_svg())


class WebTest(unittest.TestCase):
    def test_health_demo_post(self):
        code, _, body = handle("GET", "/api/health", b"")
        self.assertEqual(body, b'{"ok":true,"agente":"ara1706","porta":17060}')
        code, _, body = handle("GET", "/api/demo", b"")
        self.assertEqual(code, 200)
        self.assertIn("hero", json.loads(body))
        code, _, body = handle("POST", "/api/notebook",
                               b'{"distance_km":20,"gain_m":1000,"gear_kg":3}')
        self.assertEqual(code, 200)
        self.assertIn("metrics", json.loads(body))
        self.assertEqual(handle("GET", "/nope", b"")[0], 404)

    def test_trilingual(self):
        en = set(I18N["en"])
        self.assertGreaterEqual(len(en), 15)
        self.assertEqual(en, set(I18N["pt"]))
        self.assertEqual(en, set(I18N["es"]))
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"):
            self.assertIn(needle, PAGE)
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            self.assertIn("README.pt-BR.md", txt)
            self.assertIn("README.es.md", txt)


if __name__ == "__main__":
    unittest.main()
