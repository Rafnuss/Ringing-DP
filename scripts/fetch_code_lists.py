"""Copy the scheme code lists that Ringing DP relies on into _data/code_lists/.

The meaning of RSEA, SAFRING and EURING codes is kept in their own repositories
(see _data/code_sources.json); Ringing DP keeps only the translation tables.
This script puts a copy of each repository's lists and documents in
_data/code_lists/<repository>/, and its open questions (GitHub issues labelled
`question`) in questions.json, for the site and the tests. The copy is not
committed. Set GITHUB_TOKEN to avoid the GitHub API rate limit.

Source, for each repository:
- the folder named by the environment variable <NAME>_CODES (e.g. AFRING_CODES), or
- a checkout next to this repository (../afring-codes), or
- the GitHub archive at the pinned `ref`.

    python scripts/fetch_code_lists.py
"""
import io
import json
import os
import shutil
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "_data" / "code_lists"
FILES = ("documents.csv", "lists.csv")


def wanted(relative):
    parts = Path(relative).parts
    return (len(parts) == 1 and parts[0] in FILES) or (
        len(parts) == 2 and parts[0] == "codes" and parts[1].endswith(".csv"))


def from_folder(folder, out):
    for path in folder.rglob("*.csv"):
        relative = path.relative_to(folder)
        if wanted(relative):
            (out / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, out / relative)


def from_github(url, ref, out):
    owner_repo = url.removeprefix("https://github.com/")
    archive = f"https://codeload.github.com/{owner_repo}/tar.gz/{ref}"
    with urllib.request.urlopen(archive) as response:
        data = response.read()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        for member in tar.getmembers():
            relative = Path(*Path(member.name).parts[1:]) if len(Path(member.name).parts) > 1 else None
            if member.isfile() and relative and wanted(relative):
                (out / relative).parent.mkdir(parents=True, exist_ok=True)
                (out / relative).write_bytes(tar.extractfile(member).read())


def open_questions(url):
    """Open issues labelled `question`, as [{number, title, url, lists}]; [] if GitHub cannot be reached."""
    owner_repo = url.removeprefix("https://github.com/")
    request = urllib.request.Request(
        f"https://api.github.com/repos/{owner_repo}/issues?state=open&labels=question&per_page=100",
        headers={"Accept": "application/vnd.github+json",
                 **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})})
    try:
        with urllib.request.urlopen(request) as response:
            issues = json.load(response)
    except OSError as error:
        print(f"  could not read the issues of {owner_repo}: {error}")
        return []
    return [{"number": i["number"], "title": i["title"], "url": i["html_url"],
             "lists": [l["name"].removeprefix("list: ") for l in i["labels"] if l["name"].startswith("list: ")]}
            for i in sorted(issues, key=lambda i: i["number"]) if "pull_request" not in i]


def main():
    sources = json.loads((ROOT / "_data" / "code_sources.json").read_text())
    for key, repo in sources["repositories"].items():
        out = TARGET / key
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        folder = os.environ.get(f"{key.upper()}_CODES")
        folder = Path(folder) if folder else ROOT.parent / repo["local"]
        if folder.is_dir():
            from_folder(folder, out)
            source = folder
        else:
            from_github(repo["url"], repo["ref"], out)
            source = f"{repo['url']} at {repo['ref']}"
        n = len(list((out / "codes").glob("*.csv")))
        if not n:
            raise SystemExit(f"{key}: no code lists found in {source}")
        questions = open_questions(repo["url"])
        (out / "questions.json").write_text(json.dumps(questions, indent=1) + "\n")
        print(f"{key}: {n} lists from {source}, {len(questions)} open questions")


if __name__ == "__main__":
    main()
