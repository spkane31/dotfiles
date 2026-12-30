from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
LINTER = ROOT / "dot_agents/skills/research-assistant/scripts/doc_lint.py"
EXEMPLAR = ROOT / "dot_agents/skills/research-assistant/references/exemplar.md"


class DocLintTests(unittest.TestCase):
    def _run_linter(self, content: str) -> subprocess.CompletedProcess[str]:
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as handle:
            handle.write(content)
            temp_path = Path(handle.name)
        try:
            return subprocess.run(
                [sys.executable, str(LINTER), str(temp_path)],
                capture_output=True,
                text=True,
            )
        finally:
            temp_path.unlink(missing_ok=True)

    def test_clean_doc_with_mermaid_and_provenance_passes(self):
        doc = """---
tags: [architecture]
inspected_sha: 35dc2b4414eeaacb786fa2a10057efa94ee3c3b4
---
# Example Reference

The publisher exports cluster metadata from [ddoghq/dd-source](https://github.com/ddoghq/dd-source) into OCI artifacts.

```mermaid
flowchart LR
    A[dd-source] --> B[OCI Registry] --> C[Consumer Repo]
```

| Stage | Owner | Entry Point |
| --- | --- | --- |
| Publish | Core Infra | [`publish`](https://github.com/ddoghq/dd-source/blob/main/pkg/pub.go#L10-L20) |

<details>
<summary>Provenance</summary>

- `dd-source@35dc2b4414eeaacb786fa2a10057efa94ee3c3b4` (Fact)

</details>
"""
        result = self._run_linter(doc)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_flags_raw_git_sha_in_body(self):
        doc = """# Bad Doc

Inspected `dd-source@35dc2b4414eeaacb786fa2a10057efa94ee3c3b4` today.
"""
        result = self._run_linter(doc)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("raw-sha", result.stdout)

    def test_flags_audit_tags_in_body(self):
        doc = """# Bad Doc

The rule reads cluster YAML files (Fact).
"""
        result = self._run_linter(doc)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("audit-tag", result.stdout)

    def test_flags_bloated_table_cell(self):
        long_cell = " ".join(["word"] * 30)
        doc = f"""# Bad Doc

| Rule | Details |
| --- | --- |
| `foo` | {long_cell} |
"""
        result = self._run_linter(doc)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("table-cell-length", result.stdout)

    def test_flags_stacked_parentheticals_in_sentence(self):
        doc = """# Bad Doc

The rule loads cluster metadata (from the local workspace) and merges overrides (from staging and prod configs) before exporting.
"""
        result = self._run_linter(doc)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stacked-parentheticals", result.stdout)

    def test_ignores_markdown_links_when_counting_parentheticals(self):
        doc = """# Good Doc

See [pub.go](https://github.com/ddoghq/dd-source/blob/main/pub.go#L10) and [sub.go](https://github.com/ddoghq/dd-source/blob/main/sub.go#L20) (both generated).
"""
        result = self._run_linter(doc)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_flags_multi_hop_flow_without_mermaid(self):
        doc = """# Bad Doc

Data flows from `schedule.go -> datacenters.bzl -> oci_blob_pull -> external repos` on every build.
"""
        result = self._run_linter(doc)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing-mermaid", result.stdout)

    def test_bundled_exemplar_passes_lint(self):
        result = subprocess.run(
            [sys.executable, str(LINTER), str(EXEMPLAR)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
