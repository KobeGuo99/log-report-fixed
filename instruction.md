There is an Apache-style access log at `/app/access.log`. Each non-blank line has
the form:

```
<client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/<version>" <status> <size>
```

Parse the log and write a JSON report to `/app/report.json`. The report must
satisfy all of the following:

1. It is a single valid JSON object.
2. It has a `total_requests` field (integer) equal to the number of non-blank
   lines in the log, i.e. the total number of requests.
3. It has a `unique_ips` field (integer) equal to the number of distinct
   client IP addresses (the first field of each line).
4. It has a `top_path` field (string) equal to the request path (e.g.
   `/some/page.html`) that appears most often across all requests. If two or
   more paths are tied for the highest count, use the one that appears first
   in the log file.

Example of the expected shape (illustrative values only, not the answer):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/some/page.html"}
```

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
