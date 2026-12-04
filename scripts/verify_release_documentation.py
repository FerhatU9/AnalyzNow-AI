"""Detect contradictory portfolio release claims in repository documentation.

Only checks source files, using the Python standard library. No network calls
or Azure credentials are used.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    roadmap = (ROOT / "docs" / "ROADMAP.md").read_text(encoding="utf-8")
    azure = (ROOT / "docs" / "AZURE_DEPLOYMENT.md").read_text(encoding="utf-8")
    architecture = (ROOT / "docs" / "ARCHITECTURE.md").read_text(encoding="utf-8")
    pages = (ROOT / "docs" / "website.md").read_text(encoding="utf-8")

    must_include = [
        ("README", readme, "https://ferhatu9.github.io/AnalyzNow-AI/"),
        ("README", readme, "browser-only GitHub Pages showcase"),
        ("README", readme, "not deployed"),
        ("Roadmap", roadmap, "Repository public"),
        ("Roadmap", roadmap, "GitHub Pages is already live; Azure is not."),
        ("Architecture", architecture, "verified locally and in CI"),
        ("Azure guide", azure, "Azure has **not** been deployed or verified"),
        ("Azure guide", azure, "sha-2c70c5147db9"),
        ("Pages guide", pages, "https://ferhatu9.github.io/AnalyzNow-AI/"),
    ]
    for name, source, needle in must_include:
        if needle not in source:
            raise AssertionError(f"{name} missing expected release statement: {needle}")

    for deprecated in (
        "Private repo; PRs #8 and #9 merged",
        "Current decision: private;",
        "The private GitHub repository may be developed incrementally",
        "pending container integration verification",
        "under integration verification",
    ):
        for name, source in (("README", readme), ("Roadmap", roadmap), ("Architecture", architecture)):
            if deprecated in source:
                raise AssertionError(f"{name} still contains obsolete status: {deprecated}")

    assert (ROOT / "docs" / "index.html").is_file(), "GitHub Pages homepage missing"
    assert (ROOT / "docs" / "assets" / "matches.csv").is_file(), "Fictional page data missing"
    assert (ROOT / "docs" / "assets" / "forecast.mjs").is_file(), "Browser forecast code missing"
    print("Repository release documentation boundaries verified (Pages live; Azure not deployed).")


if __name__ == "__main__":
    main()
