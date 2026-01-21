import logging
import re
import pandas as pd
import matplotlib.pyplot as plt
import sys


# ---------------- Logging Setup ----------------
logging.basicConfig(
    filename="execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.info("Analyzer started")

# ---------------- Regex Pattern ----------------
pattern = re.compile(
    r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(\d+\.\d+\.\d+\.\d+) "
    r"(GET|POST|PUT|DELETE) "
    r"(\d{3})"
)

# ---------------- Functions ----------------
def read_log(file_path):
    with open(file_path, "r") as f:
        for line in f:
            yield line.strip()

def parse(line):
    match = pattern.match(line)
    if match:
        return match.groups()
    else:
        logging.warning(f"Invalid line: {line}")
        return None

# ---------------- Main Logic ----------------
try:
    records =[]
    if len(sys.argv) < 2:
        print("Usage: python analyzer.py <log_file_path>")
        exit()

    
    log_file = sys.argv[1]

    for line in read_log(log_file):
        data = parse(line)
        if data:
            records.append(data)

    df = pd.DataFrame(records, columns=["time", "ip", "method", "code"])
    df["code"] = df["code"].astype(int)
    df["time"] = pd.to_datetime(df["time"])
    df["date"] = df["time"].dt.date
    df["hour"] = df["time"].dt.hour
    df.to_csv("output/processed.csv", index=False)
    


    date_errors = df[df["code"] != 200].groupby("date").size()
    hour_errors = df[df["code"] != 200].groupby("hour").size()
    

    total_requests = len(df)
    total_errors = len(df[df["code"] != 200])
    error_counts = df["code"].value_counts()

    top_ips = (
        df[df["code"] != 200]
        .groupby("ip")
        .size()
        .sort_values(ascending=False)
        .head(5)
    )

    # Ensure output folder exists
    import os
    os.makedirs("output", exist_ok=True)

    # Write report
    with open("output/report.txt", "w") as f:
        f.write(f"Total Requests: {total_requests}\n")
        f.write(f"Total Errors: {total_errors}\n\n")
        f.write("Error Frequency:\n")
        f.write(error_counts.to_string())
        f.write("\n\nTop 5 Error IPs:\n")
        f.write(top_ips.to_string())
        f.write("\n\nErrors by Date:\n")
        f.write(date_errors.to_string())
        f.write("\n\nErrors by Hour:\n")
        f.write(hour_errors.to_string())

    # Plot chart
    error_counts.plot(kind="bar")
    plt.title("Error Distribution")
    plt.xlabel("Error Code")
    plt.ylabel("Count")
    plt.savefig("output/error_chart.png")
    plt.close()

    logging.info("Process completed successfully")
    print("Analysis complete. Check output folder.")

except Exception as e:
    logging.error(f"Program crashed: {e}")
    print("Program crashed. Check execution.log")
