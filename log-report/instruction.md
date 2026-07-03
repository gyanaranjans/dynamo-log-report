# Access log report

An Apache-style access log is provided at `/app/access.log` in your working
directory. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of non-empty lines in the log; each
  line is one request.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path (the target of the HTTP request, e.g.
  `/index.html`) that appears most often across all requests. If two paths are
  tied for the highest count, choose the one that reaches that count first when
  reading the log top to bottom.

Example of the required shape (values shown are illustrative, not the answer):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/index.html"}
```

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-empty request lines in
   `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path (with ties broken as
   described above).
