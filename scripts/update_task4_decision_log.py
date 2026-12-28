import csv

FILE = "evidence/task-4/Task_4_Final_50_URL_Decision_Log.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = list(reader.fieldnames)

new_fields = ["Priority Tier", "Priority Order Explanation"]

for field in new_fields:
    if field not in fields:
        fields.append(field)

for row in rows:
    status = row["Task 3 Status"]

    if status == "404":
        row["Priority Tier"] = "P1"
        row["Priority Order Explanation"] = (
            "First priority: confirmed inaccessible source URL on the simulated "
            "Vercel host. Mapped destination recovery was prioritised to restore "
            "a relevant landing page."
        )
        row["Priority Reason"] = (
            "P1: confirmed current-host 404. Estimated value: 180 organic "
            "sessions per URL using an equal-share baseline planning model. "
            "This is not measured URL-level traffic."
        )
        row["Trade-off"] = (
            "The mapped destination was used instead of independently restoring "
            "the original URL. This restores a relevant destination but does not "
            "recreate the original URL or prove historical legacy-domain behaviour."
        )

    elif status == "403":
        row["Priority Tier"] = "P2"
        row["Priority Order Explanation"] = (
            "Second priority: 403 was attributed to Vercel host-level mitigation, "
            "not confirmed missing content. Mapped redirects were included in "
            "the same deployment batch after the confirmed 404 group."
        )
        row["Priority Reason"] = (
            "P2: host-level mitigation response; content absence was not confirmed. "
            "Estimated value: 180 organic sessions per URL using an equal-share "
            "baseline planning model. This is not measured URL-level traffic."
        )
        row["Trade-off"] = (
            "Redirecting the 403 source URLs allowed mapped destinations to be "
            "tested, but the underlying host-level blocking issue and original "
            "source-path behaviour remain unresolved. The original content was "
            "not independently confirmed missing."
        )

with open(FILE, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("UPDATED ROWS:", len(rows))
print("P1 (404):", sum(r["Priority Tier"] == "P1" for r in rows))
print("P2 (403):", sum(r["Priority Tier"] == "P2" for r in rows))
print("OUTPUT:", FILE)