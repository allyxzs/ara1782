import json, os, re, sys, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from paralympic_guide.core import compute, DEMO, grafico_svg
from paralympic_guide.web import PAGE
from paralympic_guide.server import make_server
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo(self):
        r = compute(DEMO)
        self.assertEqual(len(r["stats"]), 4); self.assertTrue(r["bars"]); self.assertTrue(r["items"])
        for b in r["bars"]: self.assertTrue(0 <= b["pct"] <= 100)
    def test_invalid(self):
        with self.assertRaises(Exception): compute({**DEMO, **{"season": "spring"}})
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertTrue(grafico_svg().startswith("<svg"))
    def test_trilingual_page(self):
        for x in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"): self.assertIn(x, PAGE)
        m = re.search(r"const I18N = (\{.*\});\nconst FIELDS", PAGE, re.S)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d["pt"]), sorted(d["en"])); self.assertEqual(sorted(d["es"]), sorted(d["en"]))
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            txt = open(os.path.join(ROOT, f), encoding="utf-8").read()
            self.assertIn("README.pt-BR.md", txt); self.assertIn("README.es.md", txt)
    def test_server(self):
        srv = make_server(0); port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            health = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1782", "porta": 17820})
            demo = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertEqual(len(demo["stats"]), 4)
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/guide",
                data=json.dumps({"query": "", "season": "all", "setting": "all"}).encode(), headers={"Content-Type": "application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["stats"][0]["k"], demo["stats"][0]["k"])
            bad = urllib.request.Request(f"http://127.0.0.1:{port}/api/guide",
                data=json.dumps({"season": "spring"}).encode(), headers={"Content-Type": "application/json"})
            with self.assertRaises(urllib.error.HTTPError) as cm: urllib.request.urlopen(bad)
            self.assertEqual(cm.exception.code, 400)
        finally: srv.shutdown()
if __name__ == "__main__": unittest.main()
