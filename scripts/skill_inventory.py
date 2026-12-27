"""Read-only inventory of direct child SKILL.md files, using the stdlib only."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def skill_name(data):
    lines = data.decode("utf-8-sig").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError
    header = lines[1:lines.index("---", 1)]
    names = [line[5:].strip() for line in header if line.startswith("name:")]
    if len(names) != 1:
        raise ValueError
    value = names[0]
    if len(value) >= 2 and value[0] in ("'", '"') and value[-1] == value[0]:
        value = value[1:-1]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", value):
        raise ValueError
    return value


def inventory(roots):
    groups, skipped = {}, []
    seen = set()
    for index, root in enumerate(roots, 1):
        label = f"root{index}"
        try:
            if root.is_symlink():
                skipped.append([label, "symlink"])
                continue
            resolved = root.resolve(strict=True)
            if resolved in seen:
                continue
            seen.add(resolved)
            entries = sorted(root.iterdir())
        except (OSError, RuntimeError):
            skipped.append([label, "unavailable"])
            continue
        for entry in entries:
            location = f"{label}/{entry.name}"
            path = entry / "SKILL.md"
            try:
                if entry.is_symlink() or path.is_symlink():
                    skipped.append([location, "symlink"])
                    continue
                if not entry.is_dir():
                    continue
                if not path.is_file():
                    skipped.append([location, "missing SKILL.md"])
                    continue
                data = path.read_bytes()
                name = skill_name(data)
            except (OSError, ValueError):
                skipped.append([location, "unreadable or unsupported header"])
                continue
            digest = hashlib.sha256(data).hexdigest()
            groups.setdefault(name, {}).setdefault(digest, []).append(location)

    duplicates = {}
    copies = 0
    for name, versions in sorted(groups.items()):
        count = sum(map(len, versions.values()))
        copies += count
        if count > 1:
            duplicates[name] = {
                "status": "identical" if len(versions) == 1 else "different",
                "variants": list(versions.values()),
            }
    return {"logical_names": len(groups), "copies": copies,
            "duplicates": duplicates, "skipped": skipped}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", type=Path, nargs="+")
    result = inventory(parser.parse_args().roots)
    print(json.dumps(result, indent=2, sort_keys=True))
    if result["skipped"]:
        raise SystemExit(2)
    if any(item["status"] == "different" for item in result["duplicates"].values()):
        raise SystemExit(1)
