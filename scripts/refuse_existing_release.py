#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Stop if a GitHub Release, including a draft, already exists for a tag.

The REST endpoint GET /repos/{owner}/{repo}/releases/tags/{tag} returns only
published releases. This script lists every release instead, including drafts,
which authenticated callers with push access can see.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any


def flatten_release_pages(payload: Any) -> list[dict[str, Any]]:
    """Accept a release list, a single release, or gh api --paginate --slurp pages."""
    if payload is None:
        return []
    if isinstance(payload, dict):
        return [payload]
    if not isinstance(payload, list):
        raise ValueError("Release payload must be a JSON object or array.")
    releases: list[dict[str, Any]] = []
    for item in payload:
        if isinstance(item, list):
            releases.extend(item)
        elif isinstance(item, dict):
            releases.append(item)
        else:
            raise ValueError("Release payload contains a non-object entry.")
    return releases


def releases_for_tag(releases: Iterable[dict[str, Any]], tag: str) -> list[dict[str, Any]]:
    return [item for item in releases if item.get("tag_name") == tag]


def describe_hits(tag: str, hits: list[dict[str, Any]]) -> str:
    kinds = ", ".join("draft" if item.get("draft") else "published" for item in hits)
    return f"Release {tag} already exists ({kinds}) and will not be overwritten."


def fetch_releases(repo: str) -> list[dict[str, Any]]:
    raw = subprocess.check_output(
        [
            "gh",
            "api",
            "--paginate",
            "--slurp",
            f"repos/{repo}/releases?per_page=100",
        ],
        text=True,
    )
    return flatten_release_pages(json.loads(raw))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Exit with an error if a release or draft already exists for a tag."
    )
    parser.add_argument(
        "--tag",
        default=os.environ.get("GITHUB_REF_NAME"),
        help="Tag name to look up (default: GITHUB_REF_NAME).",
    )
    parser.add_argument(
        "--repo",
        default=os.environ.get("GITHUB_REPOSITORY"),
        help="owner/name of the repository (default: GITHUB_REPOSITORY).",
    )
    parser.add_argument(
        "--from-json",
        help="Read release JSON from a file instead of calling the GitHub API. Use '-' for stdin.",
    )
    args = parser.parse_args(argv)

    if not args.tag:
        parser.error("a tag is required (--tag or GITHUB_REF_NAME)")

    if args.from_json:
        if args.from_json == "-":
            text = sys.stdin.read()
        else:
            text = Path(args.from_json).read_text(encoding="utf-8")
        releases = flatten_release_pages(json.loads(text))
    else:
        if not args.repo:
            parser.error("a repository is required (--repo or GITHUB_REPOSITORY)")
        releases = fetch_releases(args.repo)

    hits = releases_for_tag(releases, args.tag)
    if not hits:
        return 0
    print(describe_hits(args.tag, hits))
    return 1


if __name__ == "__main__":
    sys.exit(main())
