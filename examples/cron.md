# Running on a schedule

```
*/30 * * * * cd /opt/ssl-checker && .venv/bin/python ssl_checker.py >> logs/run.log 2>&1
```
