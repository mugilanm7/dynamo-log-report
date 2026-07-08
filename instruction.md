# Access log report

The file `/app/access.log` in your working directory contains Apache/Nginx-style
access-log lines. Parse the log and write a JSON summary to `/app/report.json`.

`/app/report.json` must contain a single JSON object with exactly these keys:

- `total_requests` (integer): the number of requests, i.e. non-empty log lines.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path (the path in the `"METHOD path HTTP/..."`
  request line) that appears most frequently across all requests.

## Success criteria

1. A file exists at `/app/report.json` and contains a single valid JSON object.
2. `total_requests` equals the number of requests in the log.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path.
