from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "01-heterogeneous-potts-capacity": "heterogeneous-potts-capacity.tex",
    "02-robust-random-k-sat-variance": "robust-random-k-sat-variance.tex",
    "03-brownian-sampler-stabilization": "brownian-sampler-stabilization.tex",
    "04-conjugate-fibres-rigidity": "conjugate-fibres-rigidity.tex",
}

class RepositoryTest(unittest.TestCase):
    def test_numbered_paper_layout(self):
        dirs = {p.name for p in (ROOT / "papers").iterdir() if p.is_dir()}
        self.assertEqual(dirs, set(EXPECTED))

    def test_distinguished_entrypoint_names(self):
        for directory, filename in EXPECTED.items():
            paper = ROOT / "papers" / directory
            self.assertTrue((paper / filename).exists())
            self.assertFalse((paper / "main.tex").exists())

    def test_no_draft_names(self):
        bad = []
        for p in (ROOT / "papers").rglob("*"):
            if p.is_file() and ("revised" in p.name.lower() or re.search(r"20\d\d[-_]\d\d[-_]\d\d", p.name)):
                bad.append(str(p.relative_to(ROOT)))
        self.assertEqual(bad, [])

    def test_github_markdown_math(self):
        """Catch known GitHub math rendering failures in Markdown."""
        documents = list(ROOT.glob("*.md"))
        for folder in ("audits", "papers", "research"):
            documents.extend((ROOT / folder).rglob("*.md"))

        for path in documents:
            with self.subTest(path=path.relative_to(ROOT)):
                text = path.read_text(encoding="utf-8")
                # Ignore fenced examples and inline code in the contributor guides.
                prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
                prose = prose.replace(r"\$", "")
                self.assertNotRegex(prose, r"\\operatorname\b")
                self.assertEqual(prose.count("$$") % 2, 0)
                for display in re.findall(r"\$\$(.*?)\$\$", prose, flags=re.S):
                    # A line containing only '=' becomes a Markdown heading underline.
                    self.assertNotRegex(display, r"(?m)^[ \t]*=+[ \t]*$")
                inline = re.sub(r"\$\$.*?\$\$", "", prose, flags=re.S)
                for line in inline.splitlines():
                    self.assertEqual(line.count("$") % 2, 0, line)
                    for expr in re.finditer(r"\$[^$]*\$", line):
                        self.assertNotRegex(line[:expr.start()], r"\w-$", line)

    def test_pdf_names(self):
        expected = {filename.replace(".tex", ".pdf") for filename in EXPECTED.values()}
        expected.add("period-approximation.pdf")
        actual = {p.name for p in (ROOT / "output" / "pdf").glob("*.pdf")}
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()
