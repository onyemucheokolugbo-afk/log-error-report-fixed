# Access Log Summary

Read the Apache-style access log at `/app/access.log` and create a JSON report at `/app/report.json`.

The report must satisfy all of these success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object contains exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` is the total number of non-empty request lines in `/app/access.log`.
4. `unique_ips` is the number of distinct client IP addresses in the first field of the log lines.
5. `top_path` is the requested path that appears most often. Extract the path from the quoted HTTP request. If paths tie, choose the one that appears first in the log.
6. `total_requests` and `unique_ips` are JSON integers, and `top_path` is a JSON string.

Do not modify `/app/access.log`. Save the final result only at `/app/report.json`.

You have 120 seconds to complete the task.
