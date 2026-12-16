from pathlib import Path
import json
import unittest


class ClaudePluginTests(unittest.TestCase):
    def test_remote_mcp_and_skill(self):
        root = Path(__file__).resolve().parents[1] / "claude"
        plugin = json.loads((root / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(plugin["name"], "elham")
        self.assertEqual(plugin["displayName"], "Elham AutoML")
        server = json.loads((root / ".mcp.json").read_text())["mcpServers"]["elham"]
        self.assertEqual(server["type"], "http")
        self.assertEqual(server["oauth"], {"clientId": "elham-claude"})
        self.assertEqual(server["url"], "https://app.elham.ai/api/openai-mcp/mcp")
        skill = (root / plugin["skills"] / "elham/SKILL.md").read_text(encoding="utf8")
        for tool in ("list_model_operations", "list_prediction_outputs", "submit_prediction_labels",
                     "estimate_retrain", "retrain_model", "list_retrains"):
            self.assertIn(tool, skill)
        self.assertNotIn("ChatGPT", skill)
