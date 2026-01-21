# Log Analyzer

A Python-based project that analyzes large server log files and generates meaningful insights for IT Operations teams. The system processes logs, detects errors, finds problematic IPs, generates reports, visualizes error distribution, and provides a modern web dashboard.

---

## Features

* Reads and processes large log files (50,000+ lines supported)
* Parses logs using Regular Expressions
* Handles corrupted or invalid log entries safely
* Counts total requests and total errors
* Finds error-wise frequency
* Finds top 5 IPs causing errors
* Date-wise and hour-wise error analysis
* Generates text report and chart image
* Saves processed data to CSV
* Interactive modern web dashboard using Flask
* Logging for debugging and auditing

---

## Log Format

Each log line must be in the format:


YYYY-MM-DD HH:MM:SS IP_ADDRESS METHOD STATUS_CODE


Example:


2026-01-21 10:32:15 192.168.1.10 GET 404


---

## Folder Structure


LogFileAnalyzer/
│
├── analyzer.py        # Main log analyzer
├── app.py             # Web dashboard
├── execution.log      # Program execution logs
├── logs/
│   └── server.log     # Input log file
├── output/
│   ├── report.txt     # Summary report
│   ├── error_chart.png# Error distribution chart
│   └── processed.csv  # Processed log data


---

## What Do These Terms Mean?

### Requests

Every line in the log file represents one request. A request means one action sent to the server (opening a page, calling an API, submitting a form, etc).

### Errors

If the server response code is not 200, it is considered an error.

Examples of error codes:

* 404 – Not Found
* 403 – Forbidden
* 500 – Internal Server Error
* 503 – Service Unavailable

### Error Types

Error types are the unique error codes present in the log file (excluding 200).

---

## Installation

### 1. Install Python Libraries


pip install pandas matplotlib flask "numpy<2"


---

## Generate Sample Log Data (Optional)

Create `generate_logs.py`:

  python
import random
codes = [200, 404, 500, 403]
methods = ["GET", "POST", "PUT", "DELETE"]

with open("logs/server.log", "w") as f:
    for i in range(50000):
        f.write(f"2026-01-21 10:{i%60:02d}:{i%60:02d} 192.168.1.{random.randint(1,255)} {random.choice(methods)} {random.choice(codes)}\n")


Run:


python generate_logs.py


---

## Run Log Analyzer


python analyzer.py logs/server.log


This will generate:

* output/report.txt
* output/error_chart.png
* output/processed.csv
* execution.log

---

## Run Web Dashboard


python app.py

Open in browser:


http://127.0.0.1:5000


Dashboard shows:

* Total Requests
* Total Errors
* Unique IPs
* Error Types
* Error Distribution Table
* Top 5 Error IPs
* Errors by Hour
* Error Chart Image

---

## Output Files

### report.txt

Contains:

* Total requests
* Total errors
* Error-wise frequency
* Top 5 IPs causing errors
* Date-wise errors
* Hour-wise errors

### error_chart.png

Visual bar chart of error distribution.

### processed.csv

Processed structured data for dashboard use.



## Logging

All program execution details are stored in:

```
execution.log
```

Includes:

* Start and end of program
* Invalid log entries
* Crash errors (if any)

---

## Technologies Used

* Python
* Pandas
* Matplotlib
* Flask
* Regular Expressions

---

## Future Enhancements

* Upload log file from dashboard
* Filter by date or IP
* Real-time log monitoring
* Export reports as PDF
* Authentication for dashboard

---

## Author

Built as a real-world IT Operations automation case study project using Python.

---

## Run Summary

1. Generate or place log file in logs/server.log
2. Run analyzer:

    
   python analyzer.py logs/server.log
    
3. Run dashboard:

    
   python app.py
    
4. Open browser and view results

---

This project demonstrates log analysis, error handling, data processing, visualization, and web dashboard development using Python.
