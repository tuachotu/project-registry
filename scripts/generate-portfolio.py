"""Run from the registry root with Python 3.9+ and PyYAML."""
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import yaml

PUBLIC = ("name", "slug", "status", "category", "summary", "website",
          "app_store", "open_to_collaboration", "repositories", "last_updated")


class ProfileLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        values = super().construct_mapping(node, deep)
        if len(values) != len(node.value):
            raise ValueError("duplicate YAML key")
        return values


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def public_url(value):
    require(isinstance(value, str) and value.isascii() and
            not re.search(r"[\s\\?#@]", value), "invalid public URL")
    url = urlsplit(value)
    require(url.scheme == "https" and
            re.fullmatch(r"[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", url.netloc),
            "expected a public HTTPS hostname")


def profile(path):
    require(not path.is_symlink(), "unexpected symlink")
    lines = path.read_text(encoding="utf-8").splitlines()
    require(lines and lines[0] == "---" and "---" in lines[1:], "missing front matter")
    data = yaml.load("\n".join(lines[1:lines.index("---", 1)]), Loader=ProfileLoader)
    require(isinstance(data, dict) and set(PUBLIC) <= data.keys(), "missing metadata")
    for key in ("name", "slug", "category", "summary", "last_updated"):
        require(isinstance(data[key], str) and data[key].strip(), f"invalid {key}")
    require(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", data["slug"]), "invalid slug")
    require(data["status"] in ("active", "paused", "released"), "invalid status")
    require(date.fromisoformat(data["last_updated"]).isoformat() == data["last_updated"],
            "invalid review date")
    flag = data["open_to_collaboration"]
    require(flag is None or isinstance(flag, bool), "invalid collaboration flag")
    for key in ("website", "app_store"):
        if data[key] is not None:
            public_url(data[key])
    require(isinstance(data["repositories"], list), "invalid repositories")
    for url in data["repositories"]:
        public_url(url)
        require(re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/?", url),
                "invalid repository URL")
    return {key: data[key] for key in PUBLIC}


def shared_components(path, used):
    require(not path.is_symlink(), "unexpected symlink")
    sections = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
    for section in sections[1:]:
        heading, _, body = section.partition("\n")
        match = re.fullmatch(r"\[([^\]]+)\]\((https://github\.com/[\w-]+/[\w.-]+)\)", heading)
        require(match and body.strip(), "invalid shared component")
        name, url = match.groups()
        public_url(url)
        require(name.strip() and url.lower() not in used, "invalid or duplicate component")
        used.add(url.lower())
        yield {"category": "shared-engineering-component", "name": name,
               "summary": body.strip().splitlines()[0], "repositories": [url]}


def generate(folder, shared=None):
    projects = {}
    for path in sorted(folder.glob("*.md")):
        if path.name == "README.md":
            continue
        try:
            item = profile(path)
            slug = item["slug"]
            require(slug not in projects, "duplicate slug")
            require(path.stem == slug, "filename must match slug")
            projects[slug] = item
        except (ValueError, yaml.YAMLError) as error:
            reason = "invalid YAML" if isinstance(error, yaml.YAMLError) else str(error)
            raise ValueError(f"{path}: {reason}") from None
    require(projects, "no profiles found")
    entries = list(projects.values())
    if shared is not None:
        used = {url.rstrip("/").lower() for item in entries for url in item["repositories"]}
        entries.extend(shared_components(shared, used))
    return json.dumps(entries, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    Path("projects.json").write_text(generate(Path("projects"), Path("shared-components/README.md")), encoding="utf-8")
