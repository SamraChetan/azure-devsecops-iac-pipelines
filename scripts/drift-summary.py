"""Summarize Terraform plan JSON drift changes for Azure DevOps pipelines."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main(plan_json_path: str) -> int:
    data = json.loads(Path(plan_json_path).read_text(encoding="utf-8"))
    changes = [
        c
        for c in data.get("resource_changes", [])
        if c.get("change", {}).get("actions") not in (["no-op"], ["read"])
    ]
    print(f"Drifted resources detected: {len(changes)}")
    for item in changes:
        print(f"- {item.get('address')}: {item.get('change', {}).get('actions')}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
