from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OWNER = "venturalabs-ai"
TOKEN = os.getenv("GITHUB_TOKEN", "")
API = "https://api.github.com"


def request(path: str):
    req = urllib.request.Request(API + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as exc:
        if exc.code in {403, 404}:
            return None
        raise


def list_repositories() -> list[dict]:
    repos: list[dict] = []
    page = 1
    while True:
        query = urllib.parse.urlencode({"per_page": 100, "page": page, "sort": "full_name"})
        batch = request(f"/users/{OWNER}/repos?{query}") or []
        repos.extend(repo for repo in batch if not repo.get("archived") and not repo.get("fork"))
        if len(batch) < 100:
            break
        page += 1
    return repos


def repository_tree(repo: str, default_branch: str) -> tuple[str | None, set[str]]:
    branch_data = request(f"/repos/{OWNER}/{repo}/branches/{default_branch}") or {}
    sha = branch_data.get("commit", {}).get("sha")
    if not sha:
        return None, set()
    data = request(f"/repos/{OWNER}/{repo}/git/trees/{sha}?recursive=1") or {}
    paths = {item.get("path", "") for item in data.get("tree", []) if item.get("type") == "blob"}
    return sha, paths


def file_text(repo: str, path: str) -> str:
    data = request(f"/repos/{OWNER}/{repo}/contents/{path}")
    if not data or data.get("encoding") != "base64":
        return ""
    return base64.b64decode(data.get("content", "")).decode("utf-8", errors="replace")


def file_contains(repo: str, path: str, needle: str) -> bool:
    return needle.lower() in file_text(repo, path).lower()


def classify_repository(repo: str, paths: set[str]) -> str:
    readme = file_text(repo, "README.md").lower()
    if "curation / skill" in readme:
        return "curation-skill"
    if "incubation" in readme or "experimental" in readme:
        return "incubation"
    if any(p.startswith(".opencode/agent/") for p in paths) or "scripts/run_evals.py" in paths:
        return "agent-pack"
    if any(p in paths for p in {"package.json", "pyproject.toml", "backend/pyproject.toml", "requirements.txt"}):
        return "runtime-product"
    if repo.endswith(".github.io"):
        return "portfolio-site"
    return "reference"


def latest_head_runs(repo: str, sha: str | None) -> list[dict]:
    if not sha:
        return []
    data = request(f"/repos/{OWNER}/{repo}/actions/runs?head_sha={sha}&per_page=100") or {}
    rows = []
    for run in data.get("workflow_runs", []):
        rows.append({
            "name": run.get("name"),
            "status": run.get("status"),
            "conclusion": run.get("conclusion"),
            "event": run.get("event"),
            "html_url": run.get("html_url"),
            "run_id": run.get("id"),
        })
    return rows


def protection_state(repo: str, branch: str) -> dict:
    data = request(f"/repos/{OWNER}/{repo}/branches/{branch}/protection")
    if not data:
        return {"verified": False, "protected": False}
    checks = data.get("required_status_checks") or {}
    return {
        "verified": True,
        "protected": True,
        "strict": checks.get("strict"),
        "required_checks": [ctx.get("context") for ctx in checks.get("checks", [])],
        "enforce_admins": (data.get("enforce_admins") or {}).get("enabled"),
        "required_pull_request_reviews": bool(data.get("required_pull_request_reviews")),
    }


def score_repo(meta: dict) -> dict:
    repo = meta["name"]
    branch = meta.get("default_branch") or "main"
    sha, paths = repository_tree(repo, branch)
    test_files = sorted(p for p in paths if p.startswith("tests/") or "/test" in p.lower() or p.endswith(".test.ts"))
    eval_harness = "scripts/run_evals.py" in paths or any(p.startswith("evals/") for p in paths)
    ci_path = ".github/workflows/ci.yml"
    security_path = ".github/workflows/security.yml"
    release_path = ".github/workflows/release.yml"
    supply_chain_path = ".github/workflows/supply-chain.yml"

    checks = {
        "readme": "README.md" in paths,
        "license": "LICENSE" in paths or "LICENSE.md" in paths,
        "provenance": "PROVENANCE.md" in paths or "UPSTREAM.md" in paths or any(p.endswith("/UPSTREAM.md") for p in paths),
        "domain_tests_or_evals": bool(test_files) or eval_harness,
        "ci": ci_path in paths or ".github/workflows/evals.yml" in paths or ".github/workflows/repository-health.yml" in paths,
        "security": security_path in paths or file_contains(repo, ci_path, "bandit") or file_contains(repo, ci_path, "pip-audit") or file_contains(repo, ci_path, "gitleaks"),
        "sbom": supply_chain_path in paths or file_contains(repo, ci_path, "sbom") or file_contains(repo, release_path, "sbom"),
        "semver": "VERSION" in paths or "pyproject.toml" in paths or "backend/pyproject.toml" in paths or "package.json" in paths,
        "release": release_path in paths,
        "checksums": file_contains(repo, release_path, "SHA256SUMS") or file_contains(repo, release_path, "sha256"),
        "threat_model": "docs/THREAT_MODEL.md" in paths or "THREAT_MODEL.md" in paths,
        "dependabot": ".github/dependabot.yml" in paths,
    }
    static_score = round(100 * sum(checks.values()) / len(checks), 1)
    runs = latest_head_runs(repo, sha)
    completed = [run for run in runs if run["status"] == "completed"]
    successful = [run for run in completed if run["conclusion"] == "success"]
    protection = protection_state(repo, branch)
    evidence_complete = bool(completed) and len(completed) == len(successful) and protection.get("protected", False)

    return {
        "repository": f"{OWNER}/{repo}",
        "repository_url": meta.get("html_url"),
        "type": classify_repository(repo, paths),
        "default_branch": branch,
        "head_sha": sha,
        "head_commit_url": f"https://github.com/{OWNER}/{repo}/commit/{sha}" if sha else None,
        "static_engineering_score": static_score,
        "checks": checks,
        "test_files": len(test_files),
        "eval_harness": eval_harness,
        "head_workflow_runs": runs,
        "head_workflow_summary": {
            "total": len(runs),
            "completed": len(completed),
            "successful": len(successful),
            "all_completed_successful": bool(completed) and len(completed) == len(successful),
        },
        "branch_protection": protection,
        "production_grade": evidence_complete and static_score == 100.0,
        "production_grade_reason": (
            "Production-grade is true only when the complete static chain is present, all discovered HEAD runs are completed successfully, and branch protection is verified."
        ),
    }


def main() -> None:
    inventory = list_repositories()
    repos = [score_repo(meta) for meta in inventory]
    by_type: dict[str, int] = {}
    for repo in repos:
        by_type[repo["type"]] = by_type.get(repo["type"], 0) + 1
    data = {
        "schema_version": 3,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "owner": OWNER,
        "inventory_source": f"GET /users/{OWNER}/repos (live GitHub API; non-fork, non-archived)",
        "repositories": repos,
        "summary": {
            "repositories": len(repos),
            "by_type": by_type,
            "average_static_engineering_score": round(sum(r["static_engineering_score"] for r in repos) / max(len(repos), 1), 1),
            "repositories_with_successful_head_runs": sum(1 for r in repos if r["head_workflow_summary"]["all_completed_successful"]),
            "repositories_with_verified_branch_protection": sum(1 for r in repos if r["branch_protection"].get("protected")),
            "production_grade_projects": sum(1 for r in repos if r["production_grade"]),
        },
        "limitations": [
            "Static file presence is not proof of runtime behavior.",
            "A test-file count is not a test-case or quality score.",
            "An eval harness is not model-quality evidence without versioned external outputs.",
            "Production-grade and vulnerability claims are generated only from recorded evidence, never handwritten.",
            "If branch-protection readback is unavailable to the token, protection remains unverified rather than assumed.",
        ],
    }
    out = Path("metrics/ecosystem.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(data["summary"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
