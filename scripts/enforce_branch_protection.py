#!/usr/bin/env python3
"""Apply strict branch protection to eligible Ventura Labs repositories.

Requires VENTURA_GITHUB_ADMIN_TOKEN with repository Administration: write.
The token is read only from the environment and is never printed.

Eligibility is discovered from the live account inventory. A repository is eligible
when it is non-archived, non-fork and has a project-specific `.github/workflows/ci.yml`.
Successful check-run names are discovered from the current default-branch HEAD and
made required, avoiding stale hard-coded repository names and check contexts.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = "venturalabs-ai"
API = "https://api.github.com"
TOKEN = os.getenv("VENTURA_GITHUB_ADMIN_TOKEN")
REPORT_PATH = Path("metrics/branch-protection.json")


def request(method: str, path: str, payload: dict | None = None):
    if not TOKEN:
        raise RuntimeError("VENTURA_GITHUB_ADMIN_TOKEN is not configured")
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
    }
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(API + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"GitHub API HTTP {exc.code} for {method} {path}: {body}") from exc


def list_repositories() -> list[dict]:
    repos: list[dict] = []
    page = 1
    while True:
        query = urllib.parse.urlencode({"per_page": 100, "page": page, "sort": "full_name"})
        batch = request("GET", f"/users/{OWNER}/repos?{query}") or []
        repos.extend(repo for repo in batch if not repo.get("archived") and not repo.get("fork"))
        if len(batch) < 100:
            break
        page += 1
    return repos


def content_exists(repo: str, path: str) -> bool:
    try:
        request("GET", f"/repos/{OWNER}/{repo}/contents/{path}")
        return True
    except RuntimeError as exc:
        if "HTTP 404" in str(exc):
            return False
        raise


def eligible_repositories() -> list[dict]:
    eligible: list[dict] = []
    for meta in list_repositories():
        name = str(meta.get("name") or "")
        if not name:
            continue
        if content_exists(name, ".github/workflows/ci.yml"):
            eligible.append(meta)
    return eligible


def repo_info(meta: dict) -> tuple[str, str]:
    repo = str(meta["name"])
    branch = str(meta.get("default_branch") or "main")
    ref = request("GET", f"/repos/{OWNER}/{repo}/git/ref/heads/{urllib.parse.quote(branch, safe='')}")
    sha = (((ref.get("object") or {}).get("sha")) or "")
    if not sha:
        raise RuntimeError(f"Could not resolve {repo}:{branch}")
    return branch, sha


def successful_checks(repo: str, sha: str) -> list[str]:
    result = request("GET", f"/repos/{OWNER}/{repo}/commits/{sha}/check-runs?per_page=100")
    names: list[str] = []
    for run in result.get("check_runs") or []:
        if run.get("status") == "completed" and run.get("conclusion") == "success":
            name = str(run.get("name") or "").strip()
            if name and name not in names:
                names.append(name)
    return sorted(names)


def protect(meta: dict) -> dict:
    repo = str(meta["name"])
    branch, sha = repo_info(meta)
    checks = successful_checks(repo, sha)
    if not checks:
        raise RuntimeError(
            f"No successful checks found on {repo}:{branch} HEAD; refusing to protect with an empty gate"
        )

    payload = {
        "required_status_checks": {"strict": True, "contexts": checks},
        "enforce_admins": True,
        "required_pull_request_reviews": {
            "dismiss_stale_reviews": True,
            "require_code_owner_reviews": False,
            "required_approving_review_count": 0,
            "require_last_push_approval": False,
        },
        "restrictions": None,
        "required_linear_history": True,
        "allow_force_pushes": False,
        "allow_deletions": False,
        "block_creations": False,
        "required_conversation_resolution": True,
        "lock_branch": False,
        "allow_fork_syncing": True,
    }
    encoded = urllib.parse.quote(branch, safe="")
    request("PUT", f"/repos/{OWNER}/{repo}/branches/{encoded}/protection", payload)
    verification = request("GET", f"/repos/{OWNER}/{repo}/branches/{encoded}/protection")
    status_checks = verification.get("required_status_checks") or {}
    verified_contexts = sorted(
        item.get("context") for item in status_checks.get("checks", []) if item.get("context")
    )
    return {
        "repository": f"{OWNER}/{repo}",
        "repository_url": meta.get("html_url"),
        "branch": branch,
        "head_sha": sha,
        "head_commit_url": f"https://github.com/{OWNER}/{repo}/commit/{sha}",
        "required_checks": checks,
        "verified_required_checks": verified_contexts,
        "strict": status_checks.get("strict"),
        "enforce_admins": bool((verification.get("enforce_admins") or {}).get("enabled")),
        "required_pull_request_reviews": "required_pull_request_reviews" in verification,
        "required_linear_history": (verification.get("required_linear_history") or {}).get("enabled"),
        "allow_force_pushes": (verification.get("allow_force_pushes") or {}).get("enabled"),
        "allow_deletions": (verification.get("allow_deletions") or {}).get("enabled"),
        "required_conversation_resolution": (
            verification.get("required_conversation_resolution") or {}
        ).get("enabled"),
    }


def main() -> int:
    if not TOKEN:
        print("ERROR: VENTURA_GITHUB_ADMIN_TOKEN secret is required", file=sys.stderr)
        return 2

    candidates = eligible_repositories()
    report: list[dict] = []
    failures: list[str] = []
    for meta in candidates:
        repo = str(meta["name"])
        try:
            result = protect(meta)
            report.append(result)
            print(f"PASS {result['repository']}:{result['branch']} checks={len(result['required_checks'])}")
        except Exception as exc:
            failures.append(f"{repo}: {exc}")
            print(f"FAIL {repo}: {exc}", file=sys.stderr)

    payload = {
        "owner": OWNER,
        "eligibility": "non-archived, non-fork repositories with .github/workflows/ci.yml",
        "candidates": len(candidates),
        "protected": report,
        "failures": failures,
    }
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
