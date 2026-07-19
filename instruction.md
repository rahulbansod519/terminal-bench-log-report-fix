There is an Apache-style access log located at `/app/access.log`.

Your task is to analyze the log and generate a JSON summary report.

Requirements:

1. Count the total number of requests and store the value in the `total_requests` field.
2. Count the number of unique client IP addresses and store the value in the `unique_ips` field.
3. Determine the most frequently requested path and store the value in the `top_path` field.
4. Write the results to `/app/report.json`.

The output file must be valid JSON and contain exactly these fields:

- `total_requests`
- `unique_ips`
- `top_path`