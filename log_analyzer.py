import re
from collections import Counter

LOG_FILE = "sample.log"
REPORT_FILE = "log_summary.txt"


def analyze_log(file_path, errors_only=False):
    error_count = 0
    warning_count = 0
    info_count = 0
    login_attempts = 0
    ip_counter = Counter()

    ip_pattern = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line_lower = line.lower()

                # ----- Count log levels -----
                if "error" in line_lower:
                    error_count += 1
                    if errors_only:
                        print(line.strip())

                if "warning" in line_lower:
                    warning_count += 1

                if "info" in line_lower:
                    info_count += 1

                # ----- Login detection -----
                if "login" in line_lower:
                    login_attempts += 1

                # ----- Extract IP -----
                ips = ip_pattern.findall(line)
                for ip in ips:
                    ip_counter[ip] += 1

    except FileNotFoundError:
        print("❌ Log file not found.")
        return

    # ----- Most frequent IP -----
    top_ips = ip_counter.most_common(5)

    # ----- Prepare summary -----
    summary = (
        f"\n===== LOG ANALYSIS SUMMARY =====\n"
        f"Errors   : {error_count}\n"
        f"Warnings : {warning_count}\n"
        f"Info     : {info_count}\n"
        f"Login Attempts : {login_attempts}\n"
        f"\nTop IP Addresses:\n"
    )

    for ip, count in top_ips:
        summary += f"{ip} -> {count} times\n"

    print(summary)

    # ----- Export report -----
    with open(REPORT_FILE, "w") as report:
        report.write(summary)

    print(f"✅ Summary saved to {REPORT_FILE}")


# ---------------- RUN ----------------
if __name__ == "__main__":
    print("🔍 Log Analyzer Tool")

    path = input("Enter log file path: ").strip()
    choice = input("Show only ERROR logs? (y/n): ").lower()

    analyze_log(path, errors_only=(choice == "y"))