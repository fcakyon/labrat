#!/usr/bin/env python3
"""Load and validate Lab Rat with the Claude Code, Codex, and Antigravity CLIs."""

from __future__ import annotations

import argparse
import json
import os
import queue
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

from validate_plugins import (
    CODEX_MARKETPLACE,
    PLUGIN_DIR,
    REPO_ROOT,
    load_json,
    parse_frontmatter,
)


def expected_skills(plugin_name: str, prefixed: bool) -> set[str]:
    """Return expected skill identifiers discovered under plugin/skills/."""
    names: set[str] = set()
    for skill_md in sorted(PLUGIN_DIR.glob("skills/*/SKILL.md")):
        meta, _ = parse_frontmatter(skill_md.read_text())
        if meta and isinstance(meta.get("name"), str):
            skill_name = meta["name"]
            names.add(f"{plugin_name}:{skill_name}" if prefixed else skill_name)
    return names


def _rel_file(raw_path: str) -> str:
    """Return path relative to REPO_ROOT when possible."""
    path = Path(raw_path)
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return raw_path


def claude_findings(env: dict[str, str]) -> list[str]:
    """Run `claude plugin validate` on the marketplace root and plugin directory."""
    plugin_meta = load_json(PLUGIN_DIR / ".claude-plugin" / "plugin.json") or {}
    plugin_name = plugin_meta.get("name", "labrat")
    findings: list[str] = []

    for label, target in (("marketplace", REPO_ROOT), ("plugin", PLUGIN_DIR)):
        result = subprocess.run(
            ["claude", "plugin", "validate", str(target), "--json"],
            capture_output=True,
            text=True,
            env=env,
        )
        try:
            report = json.loads(result.stdout)
        except json.JSONDecodeError:
            detail = result.stderr.strip() or result.stdout.strip()
            findings.append(f"claude ({label}): validate exited {result.returncode}: {detail}")
            continue

        if result.returncode != 0 or not report.get("success", False):
            findings.append(f"claude ({label}): validation failed (exit {result.returncode})")

        sections = [report.get("manifest"), *(report.get("contents") or [])]
        for section in sections:
            if not isinstance(section, dict):
                continue
            file_rel = _rel_file(section.get("file", str(target)))
            for item in (*(section.get("errors") or []), *(section.get("warnings") or [])):
                loc = f" {item['path']}" if item.get("path") else ""
                findings.append(f"claude: {file_rel}:{loc} {item['message']}")

        if target == PLUGIN_DIR:
            loaded_skills = set(((report.get("provides") or {}).get("skills")) or [])
            wanted = expected_skills(plugin_name, prefixed=True)
            for missing in sorted(wanted - loaded_skills):
                findings.append(f"claude: missing skill {missing}")
            for extra in sorted(loaded_skills - wanted):
                findings.append(f"claude: unexpected skill {extra}")

    return findings


def _codex_lists(cwd: Path, env: dict[str, str]) -> tuple[dict, dict]:
    """Query hooks/list and skills/list from a stdio `codex app-server` process."""
    proc = subprocess.Popen(
        ["codex", "app-server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        cwd=cwd,
        env=env,
    )
    lines: queue.Queue[str] = queue.Queue()

    def pump() -> None:
        assert proc.stdout is not None
        for line in proc.stdout:
            lines.put(line)

    threading.Thread(target=pump, daemon=True).start()

    def call(req_id: int, method: str, params: dict) -> dict:
        assert proc.stdin is not None
        proc.stdin.write(json.dumps({"id": req_id, "method": method, "params": params}) + "\n")
        proc.stdin.flush()
        while True:
            msg = json.loads(lines.get(timeout=60))
            if msg.get("id") == req_id:
                return msg["result"]

    try:
        call(0, "initialize", {"clientInfo": {"name": "ci", "version": "0"}})
        assert proc.stdin is not None
        proc.stdin.write(json.dumps({"method": "initialized"}) + "\n")
        proc.stdin.flush()
        hooks = call(1, "hooks/list", {"cwds": [str(cwd)]})["data"][0]
        skills = call(2, "skills/list", {"cwds": [str(cwd)], "forceReload": True})["data"][0]
        return hooks, skills
    finally:
        proc.kill()
        proc.wait()


def codex_findings(home: Path, env: dict[str, str]) -> list[str]:
    """Install the Codex marketplace in an isolated home and verify skills and hooks."""
    marketplace = load_json(CODEX_MARKETPLACE)
    if not isinstance(marketplace, dict):
        return ["codex: missing .agents/plugins/marketplace.json"]

    entries = marketplace.get("plugins", [])
    run = {"capture_output": True, "text": True, "env": env}
    added = subprocess.run(["codex", "plugin", "marketplace", "add", str(REPO_ROOT)], **run)
    if added.returncode:
        return [f"codex: marketplace add failed: {added.stderr.strip()}"]

    listed_res = subprocess.run(["codex", "plugin", "list", "--json", "--available"], **run)
    if listed_res.returncode:
        return [f"codex: plugin list failed: {listed_res.stderr.strip()}"]
    listed = {p["name"] for p in json.loads(listed_res.stdout).get("available", [])}
    findings = [f"codex: marketplace entry dropped: {e['name']}" for e in entries if e["name"] not in listed]

    for name in sorted(listed):
        installed = subprocess.run(["codex", "plugin", "add", f"{name}@{marketplace['name']}"], **run)
        if installed.returncode:
            findings.append(f"codex: plugin add {name} failed: {installed.stderr.strip()}")

    hooks, skills = _codex_lists(home, env)
    findings += [f"codex: hook: {item}" for item in (*hooks.get("warnings", []), *hooks.get("errors", []))]
    findings += [f"codex: skill: {item['path']}: {item['message']}" for item in skills.get("errors", [])]

    wanted = {skill for entry in entries for skill in expected_skills(entry["name"], prefixed=True)}
    loaded = {s["name"] for s in skills.get("skills", []) if ":" in s["name"]}
    findings += [f"codex: skill missing or renamed: {s}" for s in sorted(wanted - loaded)]
    findings += [f"codex: unexpected skill: {s}" for s in sorted(loaded - wanted)]
    return findings


def antigravity_findings(home: Path, base_env: dict[str, str]) -> list[str]:
    """Validate and install the plugin with `agy` in an isolated home."""
    env = {k: v for k, v in base_env.items() if k not in ("GEMINI_HOME", "AGY_ACP_FORCE_FILE_STORAGE")}
    env["HOME"] = str(home)
    run = {"capture_output": True, "text": True, "env": env}

    plugin_meta = load_json(PLUGIN_DIR / ".claude-plugin" / "plugin.json") or {}
    plugin_name = plugin_meta.get("name", "labrat")
    expected_version = plugin_meta.get("version", "")

    findings: list[str] = []
    val = subprocess.run(["agy", "plugin", "validate", "--strict", "--json", str(PLUGIN_DIR)], **run)
    try:
        report = json.loads(val.stdout)
    except json.JSONDecodeError:
        detail = val.stderr.strip() or val.stdout.strip()
        findings.append(f"antigravity: validate exited {val.returncode}: {detail}")
        return findings

    if val.returncode != 0:
        findings.append(f"antigravity: validate --strict exited {val.returncode}")
    for item in report.get("findings", []):
        if item.get("severity") in ("error", "warning"):
            findings.append(f"antigravity: {item.get('file', '')}: {item.get('message', '')}")

    inst = subprocess.run(["agy", "plugin", "install", str(PLUGIN_DIR)], **run)
    if inst.returncode != 0:
        findings.append(f"antigravity: install failed: {inst.stderr.strip() or inst.stdout.strip()}")
        return findings

    listed = subprocess.run(["agy", "plugin", "list", "--json"], **run)
    if listed.returncode != 0:
        findings.append(f"antigravity: list failed: {listed.stderr.strip()}")
        return findings

    entries = json.loads(listed.stdout)
    match = next((e for e in entries if e.get("name") == plugin_name), None)
    if not match:
        findings.append(f"antigravity: installed plugin {plugin_name!r} missing from list")
        return findings
    if match.get("enabled") is not True:
        findings.append(f"antigravity: plugin {plugin_name!r} is not enabled")
    if match.get("source") != "antigravity":
        findings.append(f"antigravity: source {match.get('source')!r} != 'antigravity'")
    if expected_version and match.get("version") != expected_version:
        findings.append(f"antigravity: version {match.get('version')!r} != {expected_version!r}")

    loaded_skills = set(match.get("skills") or [])
    wanted = expected_skills(plugin_name, prefixed=False)
    findings += [f"antigravity: missing skill {s}" for s in sorted(wanted - loaded_skills)]
    findings += [f"antigravity: unexpected skill {s}" for s in sorted(loaded_skills - wanted)]
    return findings


def main() -> int:
    """Run selected provider CLI validators in isolated temporary directories."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("providers", nargs="*", choices=("claude", "codex", "antigravity"), help="defaults to all")
    providers = parser.parse_args().providers or ["claude", "codex", "antigravity"]

    findings: list[str] = []
    with tempfile.TemporaryDirectory(prefix="providers-") as directory:
        home = Path(directory)
        (home / ".codex").mkdir()
        env = {**os.environ, "HOME": str(home), "CODEX_HOME": str(home / ".codex")}
        if "claude" in providers:
            findings.extend(claude_findings(env))
        if "codex" in providers:
            findings.extend(codex_findings(home, env))
        if "antigravity" in providers:
            findings.extend(antigravity_findings(home, os.environ))

    findings = list(dict.fromkeys(findings))
    print("\n".join(findings) or f"{', '.join(providers)}: all plugins load cleanly")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
