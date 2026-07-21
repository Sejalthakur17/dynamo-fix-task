Parse the Apache access log at `/app/access.log` and write a JSON summary report to `/app/report.json`.

Success criteria:
1. `/app/report.json` exists and contains valid JSON.
2. The JSON object includes a `total_requests` field with the exact count of log lines.
3. The JSON object includes a `unique_ips` field with the count of distinct client IP addresses.
4. The JSON object includes a `top_path` field with the most-requested URL path.