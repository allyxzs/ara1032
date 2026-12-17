import json
import math
import os
import subprocess
import sys
import threading
import unittest
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))

from atlas_biodiversidade.core import (  # noqa: E402
    DEMO_DATASET, atlas, demo_report, grafico_svg, habitat_metrics,
    priority_label, priority_score, shannon_index,
)
from atlas_biodiversidade.server import make_server  # noqa: E402
from atlas_biodiversidade.web import I18N, render_page  # noqa: E402


def habitat(**overrides):
    base = {
        "id": "test-habitat", "name": "Test Habitat", "biome": "wetland",
        "area_ha": 100,
        "threats": [{"name": "pollution", "severity": 5}],
        "species": [
            {"name": "alpha", "group": "bird", "status": "EN",
             "abundance": 10, "endemic": True},
            {"name": "beta", "group": "fish", "status": "LC",
             "abundance": 10, "endemic": False},
        ],
    }
    base.update(overrides)
    return base


class TestCore(unittest.TestCase):
    def test_shannon_equal_abundances_is_ln_richness(self):
        self.assertAlmostEqual(shannon_index([10, 10, 10, 10]), math.log(4))

    def test_shannon_single_species_is_zero(self):
        self.assertEqual(shannon_index([42]), 0.0)
        self.assertEqual(shannon_index([]), 0.0)

    def test_habitat_metrics(self):
        metrics = habitat_metrics(habitat())
        self.assertEqual(metrics["richness"], 2)
        self.assertAlmostEqual(metrics["shannon"], round(math.log(2), 4))
        self.assertAlmostEqual(metrics["evenness"], 1.0)
        self.assertEqual(metrics["threatened"], 1)
        self.assertEqual(metrics["endemic"], 1)
        self.assertEqual(metrics["threat_pressure"], 5.0)
        # 0.5*35 + 0.5*25 + 25 + (2/20)*15 = 56.5
        self.assertEqual(metrics["priority_score"], 56.5)
        self.assertEqual(metrics["priority"], "high")

    def test_priority_score_and_labels(self):
        self.assertEqual(priority_score(20, 1.0, 1.0, 5.0), 100.0)
        self.assertEqual(priority_score(0, 0.0, 0.0, 0.0), 0.0)
        self.assertEqual(priority_label(70), "critical")
        self.assertEqual(priority_label(50), "high")
        self.assertEqual(priority_label(30), "medium")
        self.assertEqual(priority_label(29.9), "low")

    def test_demo_is_deterministic_and_complete(self):
        first, second = demo_report(), demo_report()
        self.assertEqual(first, second)
        self.assertEqual(first["totals"]["habitats"], 6)
        self.assertEqual(first["totals"]["species_records"], 42)
        self.assertEqual(first["totals"]["threatened_records"], 13)
        self.assertEqual(first["totals"]["endemic_records"], 11)
        scores = [h["priority_score"] for h in first["habitats"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(first["priority_ranking"][0], "caatinga-scrubland")
        self.assertEqual(sum(first["by_status"].values()), 42)
        self.assertEqual(sum(first["by_group"].values()), 42)

    def test_filters_by_biome_group_status_query(self):
        by_biome = atlas({**DEMO_DATASET, "filters": {"biome": "mangrove"}})
        self.assertEqual([h["id"] for h in by_biome["habitats"]],
                         ["mangrove-estuary"])

        by_group = atlas({**DEMO_DATASET, "filters": {"group": "amphibian"}})
        self.assertEqual({h["id"] for h in by_group["habitats"]},
                         {"amazon-floodplain", "atlantic-ridge"})
        self.assertTrue(all(h["matched_species"] == 1
                            for h in by_group["habitats"]))

        by_status = atlas({**DEMO_DATASET, "filters": {"status": "EN"}})
        self.assertTrue(all(h["matched_species"] >= 1
                            for h in by_status["habitats"]))
        self.assertIn("caatinga-scrubland",
                      {h["id"] for h in by_status["habitats"]})

        by_query = atlas({**DEMO_DATASET, "filters": {"query": "jaguar"}})
        self.assertEqual([h["id"] for h in by_query["habitats"]],
                         ["amazon-floodplain"])

        combined = atlas({**DEMO_DATASET, "filters": {
            "group": "bird", "status": "EN"}})
        self.assertEqual([h["id"] for h in combined["habitats"]],
                         ["caatinga-scrubland"])

        none = atlas({**DEMO_DATASET, "filters": {"query": "no-such-species"}})
        self.assertEqual(none["habitats"], [])
        self.assertEqual(none["totals"]["habitats_selected"], 0)
        # Totals still describe the full dataset.
        self.assertEqual(none["totals"]["habitats"], 6)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            atlas({})
        with self.assertRaises(ValueError):
            atlas({"habitats": []})
        bad_status = habitat()
        bad_status["species"][0]["status"] = "XX"
        with self.assertRaises(ValueError):
            atlas({"habitats": [bad_status]})
        bad_abundance = habitat()
        bad_abundance["species"][0]["abundance"] = 0
        with self.assertRaises(ValueError):
            atlas({"habitats": [bad_abundance]})
        bad_severity = habitat(threats=[{"name": "fire", "severity": 9}])
        with self.assertRaises(ValueError):
            atlas({"habitats": [bad_severity]})
        missing = habitat()
        del missing["biome"]
        with self.assertRaises(ValueError):
            atlas({"habitats": [missing]})

    def test_grafico_is_deterministic_svg(self):
        svg = grafico_svg()
        self.assertEqual(svg, grafico_svg())
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("Caatinga Dry Scrubland", svg)
        self.assertIn("53.7", svg)


class TestI18n(unittest.TestCase):
    def test_same_keys_in_three_languages(self):
        self.assertEqual(set(I18N), {"en", "pt", "es"})
        keys = {lang: set(dictionary) for lang, dictionary in I18N.items()}
        self.assertEqual(keys["en"], keys["pt"])
        self.assertEqual(keys["en"], keys["es"])
        for dictionary in I18N.values():
            self.assertTrue(all(value.strip() for value in dictionary.values()))

    def test_page_has_selector_localstorage_and_dictionaries(self):
        page = render_page()
        self.assertIn('id="langSelector"', page)
        for code in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(code, page)
        self.assertIn('localStorage.getItem("ara1032-lang")', page)
        self.assertIn('localStorage.setItem("ara1032-lang"', page)
        self.assertIn('|| "en"', page)  # English default
        self.assertIn("document.documentElement.lang", page)
        for lang in ("en", "pt", "es"):
            self.assertIn(f'"{lang}":', page)
            self.assertIn(I18N[lang]["title"], page)
        self.assertNotIn("http://", page.replace("http://127.0.0.1", ""))
        self.assertNotIn("https://", page)  # no CDN / external assets

    def test_three_readmes_exist_and_link_each_other(self):
        names = ["README.md", "README.pt-BR.md", "README.es.md"]
        contents = {}
        for name in names:
            path = os.path.join(ROOT, name)
            self.assertTrue(os.path.isfile(path), name)
            with open(path, encoding="utf-8") as handle:
                contents[name] = handle.read()
            self.assertIn("assets/demo.gif", contents[name])
        self.assertIn("README.pt-BR.md", contents["README.md"])
        self.assertIn("README.es.md", contents["README.md"])
        self.assertIn("README.md", contents["README.pt-BR.md"])
        self.assertIn("README.es.md", contents["README.pt-BR.md"])
        self.assertIn("README.md", contents["README.es.md"])
        self.assertIn("README.pt-BR.md", contents["README.es.md"])


class TestServerAndCli(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def _get(self, path):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.port}{path}", timeout=5) as response:
            return response.status, response.read().decode("utf-8")

    def test_health_demo_and_page(self):
        status, body = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1032", "porta": 10320})
        status, body = self._get("/api/demo")
        payload = json.loads(body)
        self.assertEqual(payload["report"]["totals"]["habitats"], 6)
        self.assertEqual(len(payload["dataset"]["habitats"]), 6)
        status, body = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("langSelector", body)

    def test_post_atlas_with_filters(self):
        request = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/atlas",
            data=json.dumps({**DEMO_DATASET,
                             "filters": {"biome": "wetland"}}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(request, timeout=5) as response:
            payload = json.loads(response.read())
        self.assertEqual([h["id"] for h in payload["habitats"]],
                         ["pantanal-basin"])

    def test_post_atlas_rejects_bad_payload(self):
        request = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/atlas",
            data=b'{"habitats": []}',
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(request, timeout=5)
        self.assertEqual(ctx.exception.code, 400)

    def test_cli_demo_atlas_version_and_languages(self):
        launcher = os.path.join(ROOT, "bin", "ara1032")
        demo = subprocess.run([sys.executable, launcher, "demo"],
                              capture_output=True, text=True, timeout=30)
        self.assertEqual(demo.returncode, 0)
        self.assertIn("6 habitats", demo.stdout)
        self.assertIn("Caatinga Dry Scrubland", demo.stdout)
        for lang, marker in (("pt", "Atlas de Biodiversidade"),
                             ("es", "Atlas de Biodiversidad")):
            out = subprocess.run([sys.executable, launcher, "demo",
                                  "--lang", lang],
                                 capture_output=True, text=True, timeout=30)
            self.assertEqual(out.returncode, 0)
            self.assertIn(marker, out.stdout)
        example = subprocess.run(
            [sys.executable, launcher, "atlas",
             os.path.join(ROOT, "exemplo", "atlas.json"), "--json"],
            capture_output=True, text=True, timeout=30)
        self.assertEqual(example.returncode, 0)
        self.assertEqual(json.loads(example.stdout)["totals"]["habitats"], 3)
        version = subprocess.run([sys.executable, launcher, "--version"],
                                 capture_output=True, text=True, timeout=30)
        self.assertIn("ara1032 1.0.0", version.stdout)


if __name__ == "__main__":
    unittest.main()
