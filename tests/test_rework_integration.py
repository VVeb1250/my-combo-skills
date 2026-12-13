"""Exercise the actual host plans against the staged Rework candidate."""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CandidateInstallation(unittest.TestCase):
    def test_candidate_preserves_plugin_and_skill_settings(self):
        codex = load("settings_codex_setup", "scripts/setup.py")
        claude = load("settings_claude_setup", "scripts/setup-claude.py")
        cm = json.loads((ROOT / "rework/install-manifest.json").read_text(encoding="utf-8"))
        am = json.loads((ROOT / "rework/claude-install-manifest.json").read_text(encoding="utf-8"))
        codex_raw = b'model = "keep"\n[plugins."ecc@ecc"]\nenabled = true\n'
        claude_raw = b'{"enabledPlugins":{"ecc@ecc":true},"skillOverrides":{"other":"on"}}\n'
        with tempfile.TemporaryDirectory() as tmp:
            result = codex.render_config(codex_raw, cm, Path(tmp))
            self.assertTrue(codex.tomllib.loads(result.decode())["plugins"]["ecc@ecc"]["enabled"])
        self.assertEqual(claude.render_settings(claude_raw, am), claude_raw)

    def test_legacy_disabled_skills_survive_migration(self):
        codex = load("disabled_migration_setup", "scripts/setup.py")
        old = json.loads((ROOT / "install-manifest.json").read_text(encoding="utf-8"))
        new = json.loads((ROOT / "rework/install-manifest.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            initial = codex.render_config(b'model = "keep"\n', old, home)
            migrated = codex.render_config(initial, new, home)
            before = codex.tomllib.loads(initial.decode()).get("skills", {}).get("config", [])
            after = codex.tomllib.loads(migrated.decode()).get("skills", {}).get("config", [])
            self.assertTrue(before)
            self.assertEqual(before, after)
            self.assertEqual(codex.render_config(migrated, new, home), migrated)

    def test_candidate_refuses_user_edit_and_rollback_drift(self):
        codex = load("drift_codex_setup", "scripts/setup.py")
        claude = load("drift_claude_setup", "scripts/setup-claude.py")
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / ".codex").mkdir()
            (home / ".codex/config.toml").write_text('model = "keep"\n', encoding="utf-8")
            for installer, host, manifest_path in (
                (codex, ".codex", "rework/install-manifest.json"),
                (claude, ".claude", "rework/claude-install-manifest.json"),
            ):
                with self.subTest(host=host):
                    target = home / host
                    manifest = json.loads((ROOT / manifest_path).read_text(encoding="utf-8"))
                    receipt = installer.apply(installer.build_plan(home, manifest), home / (host + "-backup"), target)
                    edited = target / "skills/combo-engineering/SKILL.md"
                    edited.write_bytes(b"user edit")
                    with self.assertRaisesRegex(ValueError, "drifted"):
                        installer.build_plan(home, manifest)
                    with self.assertRaisesRegex(ValueError, "later edit"):
                        installer.rollback(receipt, target)
                    self.assertEqual(edited.read_bytes(), b"user edit")
                    self.assertTrue((target / "skills/combo/SKILL.md").is_file())

    def test_migration_and_rollback_for_both_hosts(self):
        codex = load("migration_codex_setup", "scripts/setup.py")
        claude = load("migration_claude_setup", "scripts/setup-claude.py")
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / ".codex").mkdir()
            (home / ".codex/config.toml").write_text('model = "keep"\n', encoding="utf-8")
            (home / ".claude").mkdir()
            (home / ".claude/settings.json").write_text('{"theme":"keep"}\n', encoding="utf-8")
            for installer, host, manifest_path in (
                (codex, ".codex", "rework/install-manifest.json"),
                (claude, ".claude", "rework/claude-install-manifest.json"),
            ):
                with self.subTest(host=host):
                    target = home / host
                    installer.apply(installer.build_plan(home), home / (host + "-old-backup"), target)
                    old_entry = target / "skills/combo-deliver/SKILL.md"
                    old_bytes = old_entry.read_bytes()
                    unrelated = target / "unrelated-user-file"
                    unrelated.write_bytes(b"preserve")
                    manifest = json.loads((ROOT / manifest_path).read_text(encoding="utf-8"))
                    changes = installer.build_plan(home, manifest)
                    receipt = installer.apply(changes, home / (host + "-new-backup"), target)
                    self.assertFalse(old_entry.exists())
                    self.assertTrue((target / "skills/combo-engineering/SKILL.md").is_file())
                    self.assertTrue((target / "skills/combo-init/SKILL.md").is_file())
                    self.assertEqual(unrelated.read_bytes(), b"preserve")
                    self.assertEqual(installer.build_plan(home, manifest), [])
                    installer.rollback(receipt, target)
                    self.assertEqual(old_entry.read_bytes(), old_bytes)
                    self.assertFalse((target / "skills/combo-engineering/SKILL.md").exists())
                    self.assertFalse((target / "skills/combo-init/SKILL.md").exists())
                    self.assertEqual(unrelated.read_bytes(), b"preserve")
                    self.assertEqual(installer.build_plan(home), [])

    def test_both_hosts_plan_candidate_entry_and_policy(self):
        codex = load("rework_codex_setup", "scripts/setup.py")
        claude = load("rework_claude_setup", "scripts/setup-claude.py")
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / ".codex").mkdir()
            (home / ".codex/config.toml").write_text('model = "test"\n')
            for installer, host in ((codex, ".codex"), (claude, ".claude")):
                manifest_path = ROOT / ("rework/install-manifest.json" if host == ".codex" else "rework/claude-install-manifest.json")
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                changes = installer.build_plan(home, manifest)
                rendered = {Path(c["path"]).relative_to(home / host).as_posix(): c["after"] for c in changes}
                expected = (ROOT / "rework/skills/combo-engineering/SKILL.md").read_bytes()
                self.assertEqual(rendered["skills/combo-engineering/SKILL.md"], expected)
                init = rendered["skills/combo-init/SKILL.md"].decode("utf-8")
                self.assertIn("disable-model-invocation: true", init)
                self.assertIn("user-invocable: true", init)
                self.assertEqual(rendered["skills/combo-init/SKILL.md"], (ROOT / "rework/skills/combo-init/SKILL.md").read_bytes())
                if host == ".codex":
                    self.assertIn(b"allow_implicit_invocation: false", rendered["skills/combo-init/agents/openai.yaml"])
                self.assertIn("skills/combo/tools/project_kb.py", rendered)
                self.assertIn("skills/combo/tools/project_kb_v3.py", rendered)
                self.assertNotIn("skills/combo-deliver/SKILL.md", rendered)
                policy_path = "AGENTS.md" if host == ".codex" else "CLAUDE.md"
                policy = (ROOT / "rework/POLICY.md").read_text(encoding="utf-8").strip()
                self.assertIn(policy, rendered[policy_path].decode("utf-8"))


    def test_codex_active_override_receives_global_policy(self):
        codex = load("override_codex_setup", "scripts/setup.py")
        manifest = json.loads((ROOT / "rework/install-manifest.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            target = home / ".codex"
            target.mkdir()
            (target / "config.toml").write_text('model = "keep"\n')
            override = target / "AGENTS.override.md"
            original = b"# Personal override\nKeep my rules.\n"
            override.write_bytes(original)
            receipt = codex.apply(codex.build_plan(home, manifest), home / "backup", target)
            self.assertIn(original.rstrip(), override.read_bytes())
            self.assertIn(b"Ground before commitment", override.read_bytes())
            self.assertEqual(override.read_bytes().count(b"<!-- BEGIN COMBO -->"), 1)
            self.assertEqual(codex.build_plan(home, manifest), [])
            codex.rollback(receipt, target)
            self.assertEqual(override.read_bytes(), original)

    def test_antigravity_preserves_global_rules_and_rolls_back(self):
        agy = load("antigravity_setup", "scripts/setup-antigravity.py")
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            target = home / ".gemini"
            target.mkdir()
            rules = target / "GEMINI.md"
            original = b"# My rules\r\nKeep exactly this.\r\n"
            rules.write_bytes(original)
            unrelated = target / "unrelated"
            unrelated.write_bytes(b"keep")
            receipt = agy.helpers.apply(agy.build_plan(home), home / "backup", target)
            self.assertTrue(rules.read_bytes().startswith(original))
            policy = (ROOT / "rework/POLICY.md").read_text(encoding="utf-8").strip()
            self.assertIn(policy, rules.read_text(encoding="utf-8"))
            entry = target / "config/skills/combo-engineering/SKILL.md"
            self.assertTrue(entry.is_file())
            self.assertEqual(agy.build_plan(home), [])
            self.assertEqual(unrelated.read_bytes(), b"keep")
            entry.write_bytes(b"local edit")
            with self.assertRaises(ValueError):
                agy.build_plan(home)
            entry.write_bytes((ROOT / "rework/skills/combo-engineering/SKILL.md").read_bytes())
            agy.helpers.rollback(receipt, target)
            self.assertEqual(rules.read_bytes(), original)
            self.assertFalse(entry.exists())
            self.assertEqual(unrelated.read_bytes(), b"keep")

    def test_antigravity_global_rule_update_is_bounded(self):
        agy = load("antigravity_render", "scripts/setup-antigravity.py")
        raw = b"before\r\n<!-- BEGIN COMBO -->\nold\n<!-- END COMBO -->\r\nafter\n"
        updated = agy.render_global(raw, "new")
        self.assertEqual(updated, raw.replace(b"old", b"new"))
        self.assertEqual(agy.render_global(updated, "new"), updated)
        for invalid in (b"<!-- END COMBO -->", b"<!-- END COMBO -->\n<!-- BEGIN COMBO -->"):
            with self.assertRaises(ValueError):
                agy.render_global(invalid, "new")


if __name__ == "__main__":
    unittest.main()
