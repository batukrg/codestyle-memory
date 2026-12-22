"""The clones are real: git is told to fetch github.com addresses from a local folder instead."""

import json
import os
import stat
import subprocess
from pathlib import Path

import pytest

import github_repo
from codestyle_memory.parser import load_cards
from helpers import make_card

PROJECT_ROOT = Path(__file__).parents[1]
LINK = "https://github.com/Some-Owner/Sample.App"


def git(folder, *args):
    identity = ["-c", "user.name=Test", "-c", "user.email=test@example.com"]
    command = ["git", "-C", str(folder), *identity, *args]
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def temp_root(tmp_path, monkeypatch):
    root = tmp_path / "temp"
    root.mkdir()
    monkeypatch.setattr("tempfile.tempdir", str(root))
    return root


@pytest.fixture
def hub(tmp_path, monkeypatch):
    """Create the local folder that stands in for github.com."""
    root = tmp_path / "hub"
    root.mkdir()
    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    monkeypatch.setenv("GIT_CONFIG_KEY_0", f"url.{root.as_uri()}/.insteadOf")
    monkeypatch.setenv("GIT_CONFIG_VALUE_0", "https://github.com/")
    return root


@pytest.fixture
def origin(hub):
    """Create the repository behind `LINK`, with two commits."""
    folder = hub / "Some-Owner" / "Sample.App.git"
    folder.mkdir(parents=True)
    git(folder, "init", "--quiet")
    for text in ("first = 1\n", "second = 2\n"):
        (folder / "app.py").write_text(text, encoding="utf-8")
        git(folder, "add", "app.py")
        git(folder, "commit", "--quiet", "-m", text.strip())
    return folder


@pytest.mark.parametrize(
    "link",
    [
        "https://github.com/Some-Owner/Sample.App",
        "https://github.com/Some-Owner/Sample.App/",
        "https://github.com/Some-Owner/Sample.App.git",
        "https://www.github.com/Some-Owner/Sample.App?tab=readme-ov-file#usage",
        "http://GitHub.com/Some-Owner/Sample.App",
        "  github.com/Some-Owner/Sample.App  ",
    ],
)
def test_link_forms_name_the_same_repository(link):
    repo = github_repo.parse_link(link)

    assert repo.url == LINK
    assert repo.source_repo == "some-owner-sample.app"


@pytest.mark.parametrize(
    "link",
    [
        "",
        "my-project",
        "C:/projects/app",
        "https://github.com/owner",
        "https://gitlab.com/owner/app",
        "https://github.com.evil.example/owner/app",
        "https://user:secret@github.com/owner/app",
        "https://github.com/owner/..",
        "https://github.com/owner/.git",
        "https://github.com/--upload-pack=x/app",
        "https://github.com/owner/app name",
        "ext::sh -c calc",
    ],
)
def test_other_links_are_rejected(link):
    with pytest.raises(github_repo.GithubRepoError, match="not a GitHub repository link"):
        github_repo.parse_link(link)


def test_link_to_a_branch_or_file_is_rejected():
    with pytest.raises(github_repo.GithubRepoError, match="page inside a repository"):
        github_repo.parse_link(f"{LINK}/tree/develop")


def test_clone_is_shallow_and_reports_the_commit(origin, temp_root, capsys):
    assert github_repo.main(["clone", LINK]) == 0

    result = json.loads(capsys.readouterr().out)
    folder = Path(result["repo_path"])
    commit = git(origin, "rev-parse", "HEAD")
    assert folder.parent == temp_root.resolve()
    assert (folder / "app.py").read_text(encoding="utf-8") == "second = 2\n"
    assert git(folder, "rev-list", "--count", "HEAD") == "1"
    assert result["commit"] == commit
    assert result["source_repo"] == "some-owner-sample.app"
    assert result["repo_url"] == LINK
    assert result["line_link"] == f"{LINK}/blob/{commit}/<path>#L<line>"


def test_symbolic_links_are_not_created(origin, temp_root, tmp_path, monkeypatch):
    user_config = tmp_path / "gitconfig"
    user_config.write_text("[core]\n\tsymlinks = true\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(user_config))
    target = subprocess.run(
        ["git", "-C", str(origin), "hash-object", "-w", "--stdin"],
        input=b"../secret.txt",
        check=True,
        capture_output=True,
    ).stdout.decode()
    git(origin, "update-index", "--add", "--cacheinfo", f"120000,{target.strip()},link.txt")
    git(origin, "commit", "--quiet", "-m", "link")

    folder = github_repo.clone(github_repo.parse_link(LINK)).folder

    assert not (folder / "link.txt").is_symlink()
    assert (folder / "link.txt").read_text(encoding="utf-8") == "../secret.txt"


def test_hooks_of_the_user_do_not_run_in_the_clone(origin, temp_root, tmp_path, monkeypatch):
    hooks = tmp_path / "hooks"
    hooks.mkdir()
    hook = hooks / "post-checkout"
    hook.write_text("#!/bin/sh\ntouch hook-ran\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    user_config = tmp_path / "gitconfig"
    user_config.write_text(f"[core]\n\thooksPath = {hooks.as_posix()}\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(user_config))

    folder = github_repo.clone(github_repo.parse_link(LINK)).folder

    assert not (folder / "hook-ran").exists()


def test_failed_clone_leaves_nothing_behind(hub, temp_root, capsys):
    assert github_repo.main(["clone", LINK]) == 1

    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Error: git clone failed" in captured.err
    assert list(temp_root.iterdir()) == []


def test_empty_repository_leaves_nothing_behind(hub, temp_root):
    folder = hub / "Some-Owner" / "Sample.App"
    folder.mkdir(parents=True)
    git(folder, "init", "--quiet")

    with pytest.raises(github_repo.GithubRepoError, match="rev-parse"):
        github_repo.clone(github_repo.parse_link(LINK))

    assert list(temp_root.iterdir()) == []


def test_interrupted_clone_leaves_nothing_behind(temp_root, monkeypatch):
    def interrupt(*args, **kwargs):
        raise KeyboardInterrupt

    monkeypatch.setattr(subprocess, "run", interrupt)

    with pytest.raises(KeyboardInterrupt):
        github_repo.clone(github_repo.parse_link(LINK))

    assert list(temp_root.iterdir()) == []


def test_missing_git_is_reported(temp_root, monkeypatch):
    def not_found(*args, **kwargs):
        raise FileNotFoundError

    monkeypatch.setattr(subprocess, "run", not_found)

    with pytest.raises(github_repo.GithubRepoError, match="git is not installed"):
        github_repo.clone(github_repo.parse_link(LINK))


def test_remove_deletes_the_clone_with_its_read_only_files(origin, temp_root, capsys):
    folder = github_repo.clone(github_repo.parse_link(LINK)).folder
    objects = [path for path in (folder / ".git" / "objects").rglob("*") if path.is_file()]
    assert any(not path.stat().st_mode & stat.S_IWRITE for path in objects)

    assert github_repo.main(["remove", str(folder)]) == 0

    assert not folder.exists()
    assert temp_root.exists()


def test_remove_refuses_folders_it_did_not_create(temp_root, tmp_path, capsys):
    outside = tmp_path / "codestyle-clone-abcd1234"
    other = temp_root / "other-program"
    nested = other / "codestyle-clone-abcd1234"
    for folder in (outside, nested):
        folder.mkdir(parents=True)

    climbing = temp_root / ".." / outside.name
    for folder in (outside, other, nested, temp_root, climbing):
        assert github_repo.main(["remove", str(folder)]) == 1
        assert "refusing to delete" in capsys.readouterr().err
        assert folder.exists()


def test_remove_refuses_a_link_that_leads_out_of_the_temporary_folder(temp_root, tmp_path):
    outside = tmp_path / "precious"
    outside.mkdir()
    link = temp_root / "codestyle-clone-abcd1234"
    if os.name == "nt":
        # A junction needs no special rights on Windows, a symbolic link does.
        command = ["cmd", "/c", "mklink", "/J", str(link), str(outside)]
        subprocess.run(command, check=True, capture_output=True)
    else:
        link.symlink_to(outside, target_is_directory=True)

    with pytest.raises(github_repo.GithubRepoError, match="refusing to delete"):
        github_repo.remove_clone(link)

    assert outside.exists()


def test_remove_reports_a_folder_that_does_not_exist(temp_root):
    with pytest.raises(github_repo.GithubRepoError, match="does not exist"):
        github_repo.remove_clone(temp_root / "codestyle-clone-abcd1234")


def write_card(folder, name, evidence):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(f"## Evidence\n{evidence}\n", encoding="utf-8")


def read_info(habits_dir, capsys, link=LINK):
    assert github_repo.main(["info", link, "--habits-dir", str(habits_dir)]) == 0
    return json.loads(capsys.readouterr().out)


def test_info_without_cards(tmp_path, capsys):
    info = read_info(tmp_path / "habits", capsys)

    assert info["source_repo"] == "some-owner-sample.app"
    assert info["repo_url"] == LINK
    assert Path(info["card_folder"]) == tmp_path / "habits" / "_github" / "some-owner-sample.app"
    assert info["card_count"] == 0
    assert info["cards_from"] == []
    assert info["local_card_folder"] is None


def test_info_finds_the_cards_of_the_same_repository(tmp_path, capsys):
    folder = tmp_path / "_github" / "some-owner-sample.app"
    write_card(folder, "naming-001.md", f"- Repository: {LINK.lower()}")
    write_card(folder, "naming-002.md", f"- Repository: {LINK.lower()}")

    info = read_info(tmp_path, capsys)

    assert info["card_count"] == 2
    assert info["cards_from"] == [LINK]


def test_info_shows_that_the_cards_belong_to_another_repository(tmp_path, capsys):
    # a-b/c and a/b-c both become a-b-c.
    folder = tmp_path / "_github" / "a-b-c"
    write_card(folder, "naming-001.md", "- Repository: https://github.com/a-b/c")

    info = read_info(tmp_path, capsys, "https://github.com/a/b-c")

    assert info["cards_from"] == ["https://github.com/a-b/c"]


def test_info_points_to_cards_of_a_local_folder_with_the_same_name(tmp_path, capsys):
    write_card(tmp_path / "Sample.App", "naming-001.md", "- app.py:1")

    info = read_info(tmp_path, capsys)

    assert info["card_count"] == 0
    assert Path(info["local_card_folder"]) == tmp_path / "Sample.App"


def test_cards_of_links_are_ignored_by_git_but_still_loaded(tmp_path):
    card = make_card("naming-001", "naming", "Use short names.", "some-owner-sample.app")
    info = github_repo.describe(github_repo.parse_link(LINK), tmp_path)
    folder = Path(info["card_folder"])
    folder.mkdir(parents=True)
    (folder / "naming-001.md").write_text(card.raw_text, encoding="utf-8")

    assert load_cards(tmp_path) == ([card], [])
    ignored = Path("habits") / folder.relative_to(tmp_path) / "naming-001.md"
    assert is_ignored_by_git(ignored)
    assert not is_ignored_by_git(Path("habits/project-a/new-001.md"))


def is_ignored_by_git(path):
    command = ["git", "-C", str(PROJECT_ROOT), "check-ignore", "--quiet", path.as_posix()]
    return subprocess.run(command).returncode == 0
