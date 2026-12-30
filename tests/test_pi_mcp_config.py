import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CHEZMOI = shutil.which("chezmoi")


@unittest.skipUnless(CHEZMOI, "chezmoi is required")
class McpConfigTests(unittest.TestCase):
    def test_removes_flag_only_oauth_override_and_preserves_other_settings(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source = base / "source"
            managed = source / "dot_pi" / "agent"
            managed.mkdir(parents=True)
            shutil.copyfile(
                ROOT / "dot_pi/agent/modify_mcp-adapter.json",
                managed / "modify_mcp-adapter.json",
            )
            home = base / "home"
            target = home / ".pi/agent/mcp-adapter.json"
            target.parent.mkdir(parents=True)
            original = {
                "settings": {"idleTimeout": 20},
                "mcpServers": {
                    "atlassian": {
                        "url": "https://example.com/global/mcp",
                        "oauth": {"skipIssuerMetadataValidation": True},
                    },
                    "other": {
                        "url": "https://example.com/other/mcp",
                        "oauth": {"clientId": "fixture-client"},
                    },
                    "lucid": {"approveTools": "destructive"},
                },
            }
            target.write_text(json.dumps(original))
            config = base / "chezmoi.toml"
            config.write_text("")
            command = [
                CHEZMOI, "--config", str(config), "--source", str(source),
                "--destination", str(home), "apply", "--exclude=scripts", str(target),
            ]
            subprocess.run(command, check=True, capture_output=True, text=True)
            result = json.loads(target.read_text())
            self.assertEqual(
                result["mcpServers"]["atlassian"],
                {"url": original["mcpServers"]["atlassian"]["url"]},
            )
            self.assertEqual(result["settings"], original["settings"])
            self.assertEqual(result["mcpServers"]["other"], original["mcpServers"]["other"])
            self.assertEqual(result["mcpServers"]["lucid"]["approveTools"], "destructive")
            self.assertFalse(result["mcpServers"]["lucid"]["directTools"])
            subprocess.run(command, check=True, capture_output=True, text=True)
            self.assertEqual(json.loads(target.read_text()), result)

            # A real OAuth configuration must not be discarded with the old flag.
            result["mcpServers"]["atlassian"]["oauth"] = {
                "clientId": "configured-client",
                "skipIssuerMetadataValidation": True,
            }
            target.write_text(json.dumps(result))
            subprocess.run(command, check=True, capture_output=True, text=True)
            self.assertEqual(json.loads(target.read_text()), result)


if __name__ == "__main__":
    unittest.main()
