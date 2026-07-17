import json
import re
from collections import Counter
from pathlib import Path

INPUT_PATH = Path("/app/access.log")
OUTPUT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'^\S+\s+.*?"[A-Z]+\s+(\S+)\s+HTTP/[^\"]+"')


def main() -> None:
    total_requests = 0
    unique_ips: set[str] = set()
    path_counts: Counter[str] = Counter()
    first_seen: dict[str, int] = {}

    with INPUT_PATH.open("r", encoding="utf-8") as log_file:
        for line_number, raw_line in enumerate(log_file):
            line = raw_line.strip()
            if not line:
                continue

            fields = line.split()
            total_requests += 1
            unique_ips.add(fields[0])

            match = REQUEST_RE.search(line)
            if match:
                path = match.group(1)
                path_counts[path] += 1
                first_seen.setdefault(path, line_number)

    if not path_counts:
        raise ValueError("No valid HTTP request paths were found in /app/access.log")

    top_path = min(
        path_counts,
        key=lambda path: (-path_counts[path], first_seen[path]),
    )

    report = {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }
    OUTPUT_PATH.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
