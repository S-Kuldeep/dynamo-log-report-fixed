There is an Apache-style access log at /app/access.log. Parse it and write a
JSON summary report to /app/report.json (absolute path).

The report must be a single JSON object with exactly these keys:

1. "total_requests" — an integer: the total number of log lines (requests) in /app/access.log.
2. "unique_ips" — an integer: the number of distinct client IP addresses that appear in the log.
3. "top_path" — a string: the request path (e.g. "/index.html") that appears most often across all requests. If there is a tie, any of the tied paths is acceptable.

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. The JSON object has "total_requests", "unique_ips", and "top_path" keys with the correct types.
3. "total_requests" matches the true number of requests in /app/access.log.
4. "unique_ips" matches the true number of distinct client IPs in /app/access.log.
5. "top_path" matches the most frequently requested path in /app/access.log.
