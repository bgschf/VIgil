"""GitHub API access and shallow cloning."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import requests

from scanner.models import RepoMeta, repo_url, split_repo

API = "https://api.github.com"
_TIMEOUT = 30


class GitHubError(Exception):
    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


class CloneError(Exception):
    pass


def _rate_limited(resp) -> bool:
    if resp.status_code == 429:
        return True
    if resp.status_code != 403:
        return False
    if resp.headers.get("X-RateLimit-Remaining") == "0":
        return True
    try:
        message = str(resp.json().get("message", ""))
    except ValueError:
        message = ""
    return "rate limit" in message.lower()


class GitHubClient:
    def __init__(self, token: str | None):
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "VIgil",
        })
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"
        # Other hosts never see the GitHub token.
        self.hosted_session = requests.Session()
        self.hosted_session.headers.update({"Accept": "application/json", "User-Agent": "VIgil"})

    def _get_hosted_repo(self, host: str, owner: str, name: str) -> RepoMeta | None:
        resp = self.hosted_session.get(f"https://{host}/api/v1/repos/{owner}/{name}", timeout=_TIMEOUT)
        if resp.status_code in (403, 404, 451):
            return None
        if resp.status_code == 429:
            raise GitHubError(f"{host} API rate limit reached")
        resp.raise_for_status()
        data = resp.json()
        if data.get("private") or data.get("internal"):
            return None
        parent = (data.get("parent") or {}).get("full_name")
        return RepoMeta(
            full_name=f"{host}/{data['full_name']}",
            default_branch=data["default_branch"],
            description=data.get("description") or "",
            topics=tuple(data.get("topics") or ()),
            license_spdx=None,  # Forgejo/Gitea do not detect licenses; LIC-* falls back to the license file
            license_name=None,
            parent=f"{host}/{parent}" if parent else None,
            size_kb=int(data.get("size") or 0),
            archived=bool(data.get("archived")),
            has_issues=bool(data.get("has_issues")),
        )

    def get_repo(self, full_name: str) -> RepoMeta | None:
        """Repository metadata, or None when it does not exist or is not public."""
        host, owner, name = split_repo(full_name)
        if host:
            return self._get_hosted_repo(host, owner, name)
        resp = self.session.get(f"{API}/repos/{full_name}", timeout=_TIMEOUT)
        if _rate_limited(resp):
            raise GitHubError("GitHub API rate limit reached")
        if resp.status_code in (403, 404, 451):
            return None
        resp.raise_for_status()
        data = resp.json()
        lic = data.get("license") or {}
        return RepoMeta(
            full_name=data["full_name"],
            default_branch=data["default_branch"],
            description=data.get("description") or "",
            topics=tuple(data.get("topics") or ()),
            license_spdx=lic.get("spdx_id"),
            license_name=lic.get("name"),
            parent=(data.get("parent") or {}).get("full_name"),
            source=(data.get("source") or {}).get("full_name"),
            size_kb=int(data.get("size") or 0),
            archived=bool(data.get("archived")),
            has_issues=bool(data.get("has_issues")),
        )

    def _login(self) -> str:
        if getattr(self, "_login_cache", None) is None:
            resp = self.session.get(f"{API}/user", timeout=_TIMEOUT)
            if not resp.ok:
                raise GitHubError(f"GitHub API returned {resp.status_code} for the token's user")
            self._login_cache = resp.json()["login"]
        return self._login_cache

    def find_open_issue(self, full_name: str, title: str) -> str | None:
        """URL of an open issue with this title opened by the token's account, or None."""
        resp = self.session.get(f"{API}/repos/{full_name}/issues", timeout=_TIMEOUT,
                                params={"state": "open", "creator": self._login(), "per_page": 100})
        if not resp.ok:
            raise GitHubError(f"GitHub API returned {resp.status_code}")
        for item in resp.json():
            if item.get("title") == title and "pull_request" not in item:
                return item["html_url"]
        return None

    def create_issue(self, full_name: str, title: str, body: str) -> str:
        resp = self.session.post(f"{API}/repos/{full_name}/issues", json={"title": title, "body": body},
                                 timeout=_TIMEOUT)
        if not resp.ok:
            try:
                message = resp.json().get("message", "")
            except ValueError:
                message = ""
            raise GitHubError(f"GitHub API returned {resp.status_code}" + (f": {message}" if message else ""))
        return resp.json()["html_url"]


HISTORY_DEPTH = 100  # commits fetched for commit-message keyword checks (blobs only for the checkout)


def clone(full_name: str, branch: str, dest: Path) -> tuple[str, str]:
    """Shallow, blob-less clone of the branch into dest; return (commit sha, commit date ISO 8601)."""
    try:
        subprocess.run(
            ["git", "clone", "--quiet", "--depth", str(HISTORY_DEPTH), "--filter=blob:none", "--branch", branch,
             "--single-branch",
             f"{repo_url(full_name)}.git", str(dest)],
            check=True, capture_output=True, timeout=1800,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )
        out = subprocess.run(["git", "-C", str(dest), "log", "-1", "--format=%H%n%cI"],
                             check=True, capture_output=True, text=True).stdout.split()
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
        raise CloneError("clone failed") from exc
    return out[0], out[1]


FIELD_SEP, RECORD_SEP = "\x1f", "\x1e"  # git log --format %x1f / %x1e


def commit_messages(dest: Path, limit: int = HISTORY_DEPTH) -> tuple[tuple[str, str], ...]:
    """(sha, message) of the latest commits in a clone, newest first; empty if they cannot be read."""
    try:
        out = subprocess.run(["git", "-C", str(dest), "log", f"-{limit}", "--format=%H%x1f%B%x1e"],
                             check=True, capture_output=True, timeout=120).stdout.decode("utf-8", "replace")
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
        return ()
    commits = []
    for record in out.split(RECORD_SEP):
        sha, sep, message = record.strip("\n").partition(FIELD_SEP)
        if sep:
            commits.append((sha, message.strip()))
    return tuple(commits)
