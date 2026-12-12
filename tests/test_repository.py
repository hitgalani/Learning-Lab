from html.parser import HTMLParser
from pathlib import Path
import os
import subprocess
import sys
import unittest
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]


class HtmlReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.references.append(value)


class RepositoryTests(unittest.TestCase):
    def run_python(self, script, input_text=""):
        environment = os.environ.copy()
        environment["MPLBACKEND"] = "Agg"
        return subprocess.run(
            [sys.executable, str(ROOT / script)],
            cwd=ROOT,
            env=environment,
            input=input_text,
            capture_output=True,
            text=True,
            check=True,
            timeout=90,
        ).stdout

    def test_ai_search_examples_run(self):
        output = self.run_python(
            "CS50/CS50-Artificial-Intelligence-with-Python/00.py"
        )
        self.assertIn("A*", output)
        self.assertIn("Alpha-beta:", output)

    def test_all_machine_learning_practicals_run(self):
        output = self.run_python("Machine-Learning/ML1.py", "1\n2\n3\n4\n5\n0\n")
        for expected in (
            "employees.csv created successfully.",
            "Regression Equation:",
            "Prediction for 4 suspicious words:",
            "Predicted Grade for New Student:",
            "Predicted Grade:",
            "Program ended.",
        ):
            with self.subTest(output=expected):
                self.assertIn(expected, output)

    def test_eda_and_regression_example_runs(self):
        output = self.run_python("Machine-Learning/ML.py")
        self.assertIn("Predicted price for a 1800 sq. ft. house:", output)
        self.assertIn("Q2 completed successfully.", output)

    def test_web_pages_have_valid_local_references_and_safe_message_rendering(self):
        pages = list(ROOT.glob("Web/*.html"))
        pages.extend((ROOT / "Git-GitHub-Learning-Lab").rglob("*.html"))
        for page in pages:
            parser = HtmlReferences()
            parser.feed(page.read_text(encoding="utf-8"))
            for reference in parser.references:
                parsed = urlparse(reference)
                if parsed.scheme or reference.startswith("#") or not parsed.path:
                    continue
                with self.subTest(page=page, reference=reference):
                    self.assertTrue((page.parent / parsed.path).exists())

        college_page = (ROOT / "Web" / "Webside.html").read_text(
            encoding="utf-8"
        )
        self.assertIn(".textContent", college_page)
        self.assertNotIn(".innerHTML", college_page)

    def test_r_database_example_does_not_install_packages_or_delete_saved_rows(self):
        r_source = (ROOT / "R" / "R.r").read_text(encoding="utf-8")
        self.assertNotIn("install.packages(", r_source)
        self.assertNotIn("DELETE FROM customer", r_source)
        self.assertIn("CREATE TEMP TABLE customer", r_source)


if __name__ == "__main__":
    unittest.main()
