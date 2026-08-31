from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class RepositoryPolicyTests(unittest.TestCase):
    def test_required_documentation_files_exist(self):
        required = [
            "README.md",
            "AGENTS.md",
            "SECURITY.md",
            "CONTRIBUTING.md",
            "GOVERNANCE.md",
            "ROADMAP.md",
            "AUDIT.md",
            "docs/architecture.md",
            "docs/domain-model.md",
            "docs/data-dictionary.md",
            "docs/privacy.md",
            "docs/security.md",
            "docs/threat-model.md",
            "docs/data-quality-assurance.md",
            "docs/audit-process.md",
            "docs/reviewer-guide.md",
            "docs/technical-foundation.md",
            "docs/module-boundaries.md",
            "docs/canonical-core.md",
            "docs/data-access-rules.md",
            "docs/testing-strategy.md",
            "docs/local-development.md",
            "docs/technology-runtime.md",
            "docs/m0-validation-plan.md",
            "docs/runtime-profile.md",
            "docs/migration-safety.md",
            "docs/authentication-authorization.md",
            "docs/test-architecture.md",
            "docs/decisions/README.md",
            "docs/decisions/0001-greenfield-independence.md",
            "docs/decisions/0002-modular-monolith-first.md",
            "docs/decisions/0003-database-candidate.md",
            "docs/decisions/0004-application-stack-candidate.md",
            "docs/decisions/0005-runtime-deployment-profile.md",
            "docs/decisions/0006-migration-framework-and-safety.md",
            "docs/decisions/0007-authentication-and-authorization.md",
            "docs/decisions/0008-test-toolchain.md",
            ".github/ISSUE_TEMPLATE/audit-review.yml",
            ".github/ISSUE_TEMPLATE/audit-finding.yml",
            ".github/pull_request_template.md",
        ]
        missing = [relative for relative in required if not (ROOT / relative).is_file()]
        self.assertEqual([], missing, f"Missing required files: {missing}")

    def test_markdown_relative_file_links_resolve(self):
        documents = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *(ROOT / ".github").rglob("*.md")]
        missing = []
        for document in documents:
            content = document.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", content):
                url = urlsplit(target.strip("<>"))
                if url.scheme or url.netloc or not url.path:
                    continue
                linked = (document.parent / unquote(url.path)).resolve()
                if not linked.is_relative_to(ROOT) or not linked.is_file():
                    missing.append((document.relative_to(ROOT).as_posix(), target))
        self.assertEqual([], missing, f"Invalid repository file links: {missing}")

    def assert_git_ignored(self, relative: str):
        result = subprocess.run(
            ["git", "check-ignore", "--no-index", "--quiet", relative],
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(0, result.returncode, f"Expected {relative!r} to be ignored")

    def test_env_files_are_ignored(self):
        self.assert_git_ignored(".env")
        self.assert_git_ignored(".env.production")

    def test_database_dump_extensions_are_ignored(self):
        for relative in ("export.sql", "database.dump", "local.sqlite3", "cache.db"):
            with self.subTest(relative=relative):
                self.assert_git_ignored(relative)

    def test_backup_patterns_are_ignored(self):
        for relative in ("database.bak", "snapshot.backup", "backups/export.txt"):
            with self.subTest(relative=relative):
                self.assert_git_ignored(relative)

    def test_public_fixtures_contain_no_obvious_pii_pattern(self):
        fixture_roots = [ROOT / "fixtures", ROOT / "tests" / "fixtures", ROOT / "data" / "synthetic"]
        patterns = {
            "email": re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
            "Thai phone-like number": re.compile(r"(?<!\d)(?:\+66|0)[1-9]\d{7,8}(?!\d)"),
            "Thai national-ID-like number": re.compile(r"(?<!\d)\d{13}(?!\d)"),
        }
        findings = []
        for fixture_root in fixture_roots:
            if not fixture_root.exists():
                continue
            for path in fixture_root.rglob("*"):
                if not path.is_file():
                    continue
                try:
                    content = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                for category, pattern in patterns.items():
                    if pattern.search(content):
                        findings.append((category, path.relative_to(ROOT).as_posix()))
        self.assertEqual([], findings, f"Possible PII in public fixtures: {findings}")

    def test_repository_safety_scanner_passes(self):
        result = subprocess.run(
            [sys.executable, "scripts/check_public_repo_safety.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
