from __future__ import annotations

import argparse
import json

def classify(files: int, additions: int, deletions: int, generated: int = 0) -> dict[str, object]:
    changed = additions + deletions
    ratio = generated / files if files else 0
    if changed <= 80 and files <= 5:
        size = "small"
    elif changed <= 400 and files <= 20:
        size = "medium"
    else:
        size = "large"
    risky = size == "large" or ratio > 0.35
    return {"size": size, "changed_lines": changed, "generated_ratio": round(ratio, 2), "risky": risky}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="计算 PR 大小和风险标签")
    parser.add_argument("--files", type=int, required=True)
    parser.add_argument("--additions", type=int, required=True)
    parser.add_argument("--deletions", type=int, default=0)
    parser.add_argument("--generated", type=int, default=0)
    args = parser.parse_args(argv)
    report = classify(args.files, args.additions, args.deletions, args.generated)
    print(json.dumps(report, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
