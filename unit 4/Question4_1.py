# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path
import re
BASE = Path(__file__).parent
LOG = BASE / "server.log"
REPORT = BASE / "report.txt"
AUDIT = BASE / "audit.txt"
def main():
    sample = [
        "2026-12-01 09:00:00 INFO Server started successfully",
        "2026-12-01 09:01:00 INFO User login accepted",
        "2026-12-01 09:02:00 WARNING High memory usage detected",
        "2026-12-01 09:03:00 ERROR Database connection failed",
        "2026-12-01 09:04:00 INFO Retrying database connection",
        "2026-12-01 09:05:00 INFO Database connection restored",
        "2026-12-01 09:06:00 WARNING Disk space running low",
        "2026-12-01 09:07:00 INFO Backup process started",
        "2026-12-01 09:08:00 INFO Backup process completed",
        "2026-12-01 09:09:00 ERROR API request timeout",
        "2026-12-01 09:10:00 INFO API request received",
        "2026-12-01 09:11:00 INFO Cache refreshed",
        "2026-12-01 09:12:00 WARNING CPU usage elevated",
        "2026-12-01 09:13:00 INFO Health check passed",
        "2026-12-01 09:14:00 INFO User logout completed",
        "2026-12-01 09:15:00 ERROR File upload failed",
        "2026-12-01 09:16:00 INFO File upload retried",
        "2026-12-01 09:17:00 INFO File upload completed",
        "2026-12-01 09:18:00 WARNING Slow response detected",
        "2026-12-01 09:19:00 INFO Server shutdown requested",
    ]
    with LOG.open("w", encoding="utf-8") as file: file.write("\n".join(sample) + "\n")
    with LOG.open("r", encoding="utf-8") as file: lines = file.readlines()
    levels = Counter(re.search(r"\b(INFO|WARNING|ERROR)\b", line).group(1) for line in lines if re.search(r"\b(INFO|WARNING|ERROR)\b", line))
    words = Counter(re.findall(r"[A-Za-z]+", " ".join(lines).lower()))
    chars = sum(len(line.rstrip("\n")) for line in lines)
    report = ["SERVER LOG ANALYSIS REPORT", "=" * 28, f"Total lines: {len(lines)}", f"Total words: {sum(words.values())}", f"Total characters: {chars}", "Severity counts:"]
    report += [f"  {level}: {levels[level]}" for level in ("INFO", "WARNING", "ERROR")]
    report += ["Top 5 words:"] + [f"  {word}: {count}" for word, count in words.most_common(5)]
    with REPORT.open("w", encoding="utf-8") as file: file.write("\n".join(report) + "\n")
    with AUDIT.open("a", encoding="utf-8") as file: file.write(f"Executed at {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report)); print(f"\nCreated: {LOG.name}, {REPORT.name}; updated {AUDIT.name}")
if __name__ == "__main__": main()
