"""Discover GitHub Repo SEO tests from the repository's root test suite."""

from pathlib import Path
import unittest


def load_tests(_loader, _tests, pattern):
    skill_tests = Path(__file__).resolve().parents[1] / "skills" / "github-repo-seo" / "tests"
    return unittest.TestLoader().discover(str(skill_tests), pattern=pattern)
