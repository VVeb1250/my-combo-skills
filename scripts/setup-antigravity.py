"""Install Rework for Antigravity using native global rules and skills."""
from __future__ import annotations

import argparse
import importlib.util
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "combo_claude_packaging", Path(__file__).with_name("setup-claude.py")
)
if spec is None or spec.loader is None:
    raise ImportError("Cannot load shared Combo packaging")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)
helpers = pack._helpers

BEGIN = b"<!-- BEGIN COMBO -->"
END = b"<!-- END COMBO -->"
INDEX = "skills/combo/.combo-owned.json"


def render_global(raw: bytes, policy: str) -> bytes:
    """Replace only the managed span, or append without rewriting user bytes."""
    raw.decode("utf-8-sig")
    body = policy.strip().encode("utf-8")
    if BEGIN in body or END in body:
        raise ValueError("Policy contains managed markers")
    block = BEGIN + b"\n" + body + b"\n" + END
    counts = (raw.count(BEGIN), raw.count(END))
    if counts == (1, 1):
        start, end = raw.index(BEGIN), raw.index(END)
        if end < start:
            raise ValueError("Reversed Combo markers")
        return raw[:start] + block + raw[end + len(END):]
    if counts != (0, 0):
        raise ValueError("Duplicate or unbalanced Combo markers")
    separator = b"" if not raw or raw.endswith(b"\n\n") else (
        b"\n" if raw.endswith(b"\n") else b"\n\n"
    )
    return raw + separator + block + b"\n"


def build_plan(home: Path) -> list[dict]:
    root = Path(home).expanduser().resolve() / ".gemini"
    config = root / "config"
    pack._assert_target(config, root)
    if helpers._is_link(root) or helpers._is_link(config):
        raise ValueError("Unsafe Antigravity configuration directory")
    # Share the host-neutral Rework source collection, omitting Codex metadata
    # and Claude-specific agent adapters. No plugin settings are modified.
    manifest = json.loads(
        (ROOT / "rework/claude-install-manifest.json").read_text(encoding="utf-8")
    )
    packages = pack._manifest_package_roots(manifest)
    target, _ = pack._collect_sources(packages, config, manifest)
    pack._validate_links(target)
    for name in packages:
        relative = f"skills/{name}/SKILL.md"
        pack._frontmatter(target[relative].decode("utf-8"), Path(relative), name)

    index = config / INDEX
    pack._assert_target(index, root)
    previous = pack._read_owned_index(index, config, packages, manifest)
    if any(not any(path.startswith(f"{base}/") for base in packages.values())
           for path in previous):
        raise ValueError("Antigravity receipt includes non-skill paths")
    for base in packages.values():
        for relative, path in pack._existing_package_files(config, base, INDEX):
            if relative != INDEX and relative not in target and relative not in previous:
                raise ValueError(f"Unknown file collides with Combo package: {path}")
    for relative, checksum in previous.items():
        path = config / relative
        pack._assert_target(path, root)
        if helpers.digest(pack._read_file(path)) != checksum:
            raise ValueError(f"Owned file drifted: {path}")

    desired = {config / relative: data for relative, data in target.items()}
    for relative in previous.keys() - target.keys():
        desired[config / relative] = None
    desired[index] = pack._ownership_bytes(target, manifest)

    # GEMINI.md is an always-on global rule on both current and earlier IDEs.
    # Do not create another copy in AGENTS.md or modular rule directories.
    global_path = root / "GEMINI.md"
    pack._assert_target(global_path, root)
    policy = (ROOT / "rework/POLICY.md").read_text(encoding="utf-8")
    desired[global_path] = render_global(pack._read_file(global_path) or b"", policy)
    if len(desired[global_path]) > 24000:
        raise ValueError("GEMINI.md exceeds Antigravity rule limit; reconcile before installing")

    changes = []
    for path, after in sorted(desired.items(), key=lambda row: str(row[0])):
        pack._assert_target(path, root)
        before = pack._read_file(path)
        if path not in (global_path, index):
            relative = path.relative_to(config).as_posix()
            if before is not None and before != after and relative not in previous:
                raise ValueError(f"Unowned Combo skill collision: {path}")
        if before != after:
            changes.append({"path": path, "before": before, "after": after})
    return changes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("plan", "apply", "verify", "rollback"))
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    root = args.home.expanduser().resolve() / ".gemini"
    if args.action == "rollback":
        if args.receipt is None:
            parser.error("rollback requires --receipt")
        helpers.rollback(args.receipt, root)
        print("Antigravity rollback complete")
        return
    changes = build_plan(args.home)
    if args.action == "plan":
        print(json.dumps(helpers.summarize(changes), indent=2))
    elif args.action == "verify":
        if changes:
            raise SystemExit(f"Installed files differ: {len(changes)} paths")
        print("Antigravity installed bytes match source")
    else:
        receipt = helpers.apply(
            changes, ROOT / "backups" / f"antigravity-{time.time_ns()}", root
        )
        print(f"Applied {len(changes)} paths. Receipt: {receipt}" if receipt
              else "Already installed, no changes")


if __name__ == "__main__":
    main()
