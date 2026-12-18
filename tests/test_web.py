import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")


class ResultParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_result = False
        self.result = ""

    def handle_starttag(self, tag, attrs):
        if tag == "pre" and dict(attrs).get("id") == "test-result":
            self.in_result = True

    def handle_endtag(self, tag):
        if tag == "pre":
            self.in_result = False

    def handle_data(self, data):
        if self.in_result:
            self.result += data


@unittest.skipUnless(CHROME, "Chrome or Chromium is required for browser tests")
class WebTableTest(unittest.TestCase):
    def run_table(self, saved_hidden):
        rows = []
        for name, distance, flight in (
                ("A", 300, 500), ("B", 200, 10), ("C", 300, 100),
                ("D", None, 1), ("E", 300, None), ("F", None, None)):
            row = [None] * 23
            row[0], row[2], row[3], row[5], row[14], row[22] = name, "Drive", "A", distance, flight, ""
            rows.append(row)
        fixture = (
            '<script>const VERSION="test"; const HEAD=' + json.dumps([f"Column {i}" for i in range(23)])
            + '; const ROWS=' + json.dumps(rows) + '; const META=' + json.dumps([{} for _ in rows])
            + ';</script>'
        )
        setup = '<script>localStorage.removeItem("hiddenCols");'
        if saved_hidden is not None:
            setup += 'localStorage.setItem("hiddenCols",' + json.dumps(json.dumps(saved_hidden)) + ');'
        setup += '</script>'
        checks = """
<script>
window.addEventListener('load', () => setTimeout(() => {
  const result = {};
  const names = () => table.getData('active').map(row => row.c0);
  result.hidden = [6, 7, 8].map(i => !table.getColumn('c' + i).isVisible());
  result.initial = names();
  table.setSort([{column: 'c14', dir: 'asc'}, {column: 'c5', dir: 'desc'}]);
  setTimeout(() => {
    result.flightFirst = names();
    table.setSort([{column: 'c5', dir: 'asc'}]);
    setTimeout(() => {
      result.rangeAscending = table.getData('active').map(row => row.c5);
      const header = table.getColumn('c14').getElement();
      header.dispatchEvent(new MouseEvent('click', {bubbles: true, shiftKey: true}));
      header.dispatchEvent(new MouseEvent('click', {bubbles: true, shiftKey: true}));
      setTimeout(() => {
        result.shiftClick = names();
        document.getElementById('reset').click();
        setTimeout(() => {
          result.reset = names();
          const output = document.createElement('pre');
          output.id = 'test-result';
          output.textContent = JSON.stringify(result);
          document.body.appendChild(output);
        }, 50);
      }, 50);
    }, 50);
  }, 50);
}, 50));
</script>
"""
        page = (ROOT / "web/index.html").read_text(encoding="utf-8")
        page = page.replace("<head>", f'<head><base href="{html.escape((ROOT / "web").as_uri())}/">{setup}', 1)
        page = page.replace('<script src="data.js"></script>', fixture)
        page = page.replace("</body>", checks + "</body>")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp, "test.html")
            path.write_text(page, encoding="utf-8")
            result = subprocess.run(
                [CHROME, "--headless", "--disable-gpu", "--disable-dev-shm-usage",
                 "--user-data-dir=" + os.path.join(temp, "profile"),
                 "--virtual-time-budget=3000", "--dump-dom", path.as_uri()],
                text=True, capture_output=True, timeout=30, check=True,
            )
        parser = ResultParser()
        parser.feed(result.stdout)
        self.assertTrue(parser.result, result.stderr)
        return json.loads(parser.result)

    def test_default_sort_visibility_and_empty_values(self):
        result = self.run_table(None)
        self.assertEqual(result["hidden"], [True, True, True])
        self.assertEqual(result["initial"], ["C", "A", "E", "B", "D", "F"])
        self.assertEqual(result["flightFirst"], ["D", "B", "C", "A", "E", "F"])
        self.assertEqual(result["rangeAscending"], [200, 300, 300, 300, None, None])
        self.assertEqual(result["shiftClick"], ["B", "C", "A", "E", "D", "F"])
        self.assertEqual(result["reset"], result["initial"])

    def test_saved_column_visibility_takes_precedence(self):
        self.assertEqual(self.run_table(["c6"])["hidden"], [True, False, False])


if __name__ == "__main__":
    unittest.main()
