"""Download a GitHub repository into a temporary folder for reading, and delete it afterwards.

Used by the extract-coding-habits and write-in-my-style skills. Needs only git and the standard
library, so it runs from any project:

    github_repo.py info <link> --habits-dir <folder>   names and existing cards, no download
    github_repo.py clone <link>                        shallow clone in the temporary folder
    github_repo.py remove <repo_path>                  delete that clone

Results are printed as JSON. Nothing from the downloaded repository is ever run.
"""

import argparse
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

# Git ignores this subfolder of the habits folder; ingest_habits reads it like any other.
LINKED_CARDS_DIR = "_github"

_CLONE_PREFIX = "codestyle-clone-"
_OWNER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
_NAME = re.compile(r"[A-Za-z0-9._-]+")
_CARD_ORIGIN = re.compile(r"^- Repository: <?(https://github\.com/[^\s>]+)", re.MULTILINE)
_CLONE_CONFIG = (
    "core.symlinks=false",  # a link could point to a private file outside the clone
    "core.hooksPath=/dev/null",  # hooks of the user might run files of the repository
    "http.lowSpeedLimit=1000",  # give up when the connection stalls for a minute
    "http.lowSpeedTime=60",
)
_GIT_ENVIRONMENT = {
    "GIT_TERMINAL_PROMPT": "0",  # fail instead of waiting for a password
    "GCM_INTERACTIVE": "never",
    "GIT_LFS_SKIP_SMUDGE": "1",
}


class GithubRepoError(Exception):
    """A link, a download or a deletion failed; the message is meant for the user."""


@dataclass(frozen=True)
class GithubRepo:
    """A repository on github.com."""

    owner: str
    name: str

    @property
    def url(self) -> str:
        """Return the address of the repository's page, which is also its clone address."""
        return f"https://github.com/{self.owner}/{self.name}"

    @property
    def source_repo(self) -> str:
        """Return the name its cards are stored under; GitHub names ignore case, so this does."""
        return f"{self.owner}-{self.name}".lower()


@dataclass(frozen=True)
class Clone:
    """A downloaded repository."""

    folder: Path
    commit: str


def main(argv: Sequence[str] | None = None) -> int:
    """Run one command, print its result as JSON and return the process exit code."""
    args = parse_args(argv)
    try:
        if args.command == "info":
            result = describe(parse_link(args.link), args.habits_dir)
        elif args.command == "clone":
            repo = parse_link(args.link)
            result = _describe_clone(repo, clone(repo))
        else:
            remove_clone(args.repo_path)
            result = {"removed": str(args.repo_path)}
    except (GithubRepoError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


def parse_link(link: str) -> GithubRepo:
    """Read the owner and name from a repository link.

    Raises:
        GithubRepoError: If it is not the address of a repository on github.com.
    """
    link = link.strip()
    parts = urlsplit(link if "://" in link else f"https://{link}")
    owner, _, rest = parts.path.strip("/").partition("/")
    name, _, page = rest.partition("/")
    name = name.removesuffix(".git")
    if (
        parts.scheme not in {"http", "https"}
        or parts.netloc.lower() not in {"github.com", "www.github.com"}
        or not _OWNER.fullmatch(owner)
        or not _NAME.fullmatch(name)
        or name in {".", ".."}
    ):
        raise GithubRepoError(
            "not a GitHub repository link; expected https://github.com/<owner>/<repository>"
        )
    repo = GithubRepo(owner, name)
    if page:
        raise GithubRepoError(
            f"the link leads to a page inside a repository; only the default branch can be "
            f"analyzed, with the link {repo.url}"
        )
    return repo


def describe(repo: GithubRepo, habits_dir: Path) -> dict[str, object]:
    """Return the repository's names and which cards the habits folder already has for it."""
    card_folder = habits_dir / LINKED_CARDS_DIR / repo.source_repo
    cards = sorted(card_folder.glob("*.md"))
    origins = {
        origin.lower()
        for card in cards
        for origin in _CARD_ORIGIN.findall(card.read_text(encoding="utf-8", errors="replace"))
    }
    local_folder = habits_dir / repo.name
    return {
        "source_repo": repo.source_repo,
        "repo_url": repo.url,
        "card_folder": str(card_folder),
        "card_count": len(cards),
        "cards_from": sorted(
            repo.url if origin == repo.url.lower() else origin for origin in origins
        ),
        "local_card_folder": str(local_folder) if any(local_folder.glob("*.md")) else None,
    }


def clone(repo: GithubRepo) -> Clone:
    """Download the newest commit of the default branch into a new temporary folder.

    Whatever stops it, an error or the user, the folder is deleted again.

    Raises:
        GithubRepoError: If git is missing or fails.
    """
    folder = Path(tempfile.mkdtemp(prefix=_CLONE_PREFIX)).resolve()
    # Printed first, so that the folder can still be removed if this process is killed.
    print(f"Cloning {repo.url} into {folder}", file=sys.stderr, flush=True)
    try:
        options = [option for setting in _CLONE_CONFIG for option in ("--config", setting)]
        _run_git(
            "clone",
            "--quiet",
            "--depth",
            "1",
            "--no-recurse-submodules",
            *options,
            "--",
            repo.url,
            str(folder),
        )
        return Clone(folder, _run_git("-C", str(folder), "rev-parse", "--verify", "HEAD"))
    except BaseException:
        remove_clone(folder)
        raise


def remove_clone(folder: Path) -> None:
    """Delete a folder made by `clone`, including git's read-only files.

    Raises:
        GithubRepoError: If the folder is not such a clone, or cannot be deleted.
    """
    # Resolving first exposes "..", symbolic links and junctions that lead somewhere else.
    path = folder.resolve()
    if path.parent != Path(tempfile.gettempdir()).resolve() or not path.name.startswith(
        _CLONE_PREFIX
    ):
        raise GithubRepoError(f"refusing to delete {folder}: not a clone made by this script")
    if not path.is_dir():
        raise GithubRepoError(f"{path} does not exist")
    try:
        # Python 3.12 renamed the argument; the handler suits both.
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=_delete_read_only)
        else:
            shutil.rmtree(path, onerror=_delete_read_only)
    except OSError as exc:
        raise GithubRepoError(f"could not delete {path}, delete it by hand: {exc}") from exc


def parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    """Read the command line."""
    parser = argparse.ArgumentParser(description="Fetch a GitHub repository for reading.")
    commands = parser.add_subparsers(dest="command", required=True)
    info = commands.add_parser("info", help="show the names and existing cards of a repository")
    info.add_argument("link")
    info.add_argument("--habits-dir", type=Path, required=True, help="folder of the habit cards")
    commands.add_parser("clone", help="download into a temporary folder").add_argument("link")
    remove = commands.add_parser("remove", help="delete a downloaded repository")
    remove.add_argument("repo_path", type=Path)
    return parser.parse_args(argv)


def _describe_clone(repo: GithubRepo, result: Clone) -> dict[str, object]:
    """Return what the skill needs to read the clone and to link to its lines."""
    return {
        "source_repo": repo.source_repo,
        "repo_url": repo.url,
        "repo_path": str(result.folder),
        "commit": result.commit,
        "commit_link": f"{repo.url}/tree/{result.commit}",
        "line_link": f"{repo.url}/blob/{result.commit}/<path>#L<line>",
    }


def _run_git(*args: str) -> str:
    """Run git without a shell and return its output.

    Raises:
        GithubRepoError: If git is missing or reports an error.
    """
    try:
        result = subprocess.run(
            ["git", *args],
            env={**os.environ, **_GIT_ENVIRONMENT},
            stdin=subprocess.DEVNULL,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError as exc:
        raise GithubRepoError("git is not installed or not on PATH") from exc
    if result.returncode != 0:
        command = next(arg for arg in args if arg in {"clone", "rev-parse"})
        raise GithubRepoError(f"git {command} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def _delete_read_only(function: Callable[[str], object], path: str, _error: object) -> None:
    """Make a file writable and delete it again; Windows refuses to delete read-only files."""
    os.chmod(path, stat.S_IWRITE)
    function(path)


if __name__ == "__main__":
    sys.exit(main())
