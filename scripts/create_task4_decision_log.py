import csv
import os

BASE = "https://oak-elm-organic-recovery.vercel.app"
PREVIEW = "https://oak-elm-organic-recovery-git-task-4-deployment-bushrayousafwork.vercel.app"

with open("url-map.csv", encoding="utf-8-sig") as f:
    mappings = list(csv.DictReader(f))

with open(
    os.path.join(os.environ["TEMP"], "Oak_Elm_Legacy_URL_List_Crawl_19_Dec.csv"),
    encoding="utf-8-sig"
) as f:
    crawl = list(csv.DictReader(f))

with open(
    "evidence/task-4/Task_4_All_50_Redirect_Audit.csv",
    encoding="utf-8-sig"
) as f:
    audits = list(csv.DictReader(f))

status_by_url = {
    row["Address"].replace(BASE, "").rstrip("/") or "/": row["Status Code"]
    for row in crawl
}

audit_by_url = {
    row["Source"].replace(PREVIEW, ""): row
    for row in audits
}

output = "evidence/task-4/Task_4_Final_50_URL_Decision_Log.csv"
os.makedirs("evidence/task-4", exist_ok=True)

fields = [
    "Page Type", "Page Name", "Legacy URL", "Task 3 Status",
    "Task 3 Finding", "Mapped Destination", "Task 4 Fix",
    "Live Redirect Status", "Live Destination Status",
    "Live Audit Result", "Estimated Traffic Value",
    "Priority Reason", "Decision", "Second Batch",
    "Trade-off"
]

rows = []

for item in mappings:
    old = item["old_url"]
    new = item["new_url"]
    status = status_by_url.get(old.rstrip("/") or "/", "Not matched")
    audit = audit_by_url.get(old, {})

    finding = (
        "404 - missing URL on simulated Preview host"
        if status == "404"
        else "403 - Vercel host mitigation; content not confirmed missing"
        if status == "403"
        else "Check original crawl record"
    )

    result = audit.get("Result", "Not verified")
    redirect_status = audit.get("Redirect Status", "")
    destination_status = audit.get("Destination Status", "")

    rows.append({
        "Page Type": item["page_type"],
        "Page Name": item["page_name"],
        "Legacy URL": old,
        "Task 3 Status": status,
        "Task 3 Finding": finding,
        "Mapped Destination": new,
        "Task 4 Fix": "Single-hop temporary 307 redirect",
        "Live Redirect Status": redirect_status,
        "Live Destination Status": destination_status,
        "Live Audit Result": result,
        "Estimated Traffic Value": "180 organic sessions (equal-share estimate; baseline period)",
        "Priority Reason": (
            "Restore relevant URL access and preserve migration mapping; "
            "planning estimate only, not measured URL traffic."
        ),
        "Decision": "Included in first deployment batch",
        "Second Batch": (
            "Review permanent 301/308 after production approval; "
            "validate with original-domain/GSC data when available."
        ),
        "Trade-off": (
            "Used temporary 307 redirects rather than permanent redirects "
            "to allow validation before production migration."
        )
    })

with open(output, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("TOTAL DECISION LOG ROWS:", len(rows))
print("TASK 3 STATUS COUNTS:")
from collections import Counter
print(Counter(row["Task 3 Status"] for row in rows))
print("AUDIT RESULTS:", Counter(row["Live Audit Result"] for row in rows))
print("OUTPUT:", output)