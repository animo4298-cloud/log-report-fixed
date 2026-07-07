The file /app/access.log is an Apache-style access log. Each non-empty line has the form:

<client_ip> - - [<timestamp>] "<METHOD> <path> HTTP/1.1" <status> <bytes>

Analyze it and write a summary report to /app/report.json. The report must be a single JSON object containing exactly the three keys "total_requests", "unique_ips", and "top_path" — no other keys.

Success criteria:

1. /app/report.json exists and contains a single JSON object with exactly the keys "total_requests", "unique_ips", and "top_path".
2. "total_requests" is an integer equal to the number of non-empty lines in /app/access.log.
3. "unique_ips" is an integer equal to the number of distinct client IP addresses, where the client IP is the first whitespace-separated field of each non-empty line.
4. "top_path" is a string equal to the request path that occurs most often across the log's quoted request lines (the log contains a single most frequent path, so no tie-breaking is needed).

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
