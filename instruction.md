An Apache-style access log is available at `/app/access.log`.

Analyse the log and write a JSON report to `/app/report.json` containing exactly
these three fields:

| Field            | Type    | Description                                      |
|------------------|---------|--------------------------------------------------|
| `total_requests` | integer | Total number of log lines (one request per line) |
| `unique_ips`     | integer | Number of distinct client IP addresses           |
| `top_path`       | string  | The URL path with the highest request count      |

The file must be valid JSON. No other output files are required.

You have 120 seconds to complete the task.