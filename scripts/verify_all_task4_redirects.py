import csv
import urllib.request
import urllib.error
import urllib.parse

BASE = "https://oak-elm-organic-recovery-git-task-4-deployment-bushrayousafwork.vercel.app"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect)

with open("url-map.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

results = []

for row in rows:
    old = urllib.parse.urlsplit(row["old_url"])
    new = urllib.parse.urlsplit(row["new_url"])

    source = BASE + old.path
    if old.query:
        source += "?" + old.query

    expected = new.path.rstrip("/") or "/"

    try:
        opener.open(source)
        status = 200
        location = ""
    except urllib.error.HTTPError as e:
        status = e.code
        location = e.headers.get("Location", "")

    destination = urllib.parse.urljoin(source, location) if location else ""
    actual = urllib.parse.urlsplit(destination).path.rstrip("/") or "/" if destination else ""

    dest_status = "Not checked"
    if actual == expected:
        try:
            dest_status = urllib.request.urlopen(destination).status
        except urllib.error.HTTPError as e:
            dest_status = e.code

    result = "PASS" if status in (301, 302, 307, 308) and actual == expected and dest_status == 200 else "CHECK"

    results.append({
        "Source": source,
        "Redirect Status": status,
        "Expected Destination": expected,
        "Actual Destination": actual,
        "Destination Status": dest_status,
        "Result": result
    })

with open("evidence/task-4/Task_4_All_50_Redirect_Audit.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("TOTAL:", len(results))
print("PASS:", sum(r["Result"] == "PASS" for r in results))
print("CHECK:", sum(r["Result"] == "CHECK" for r in results))
print("REPORT: evidence/task-4/Task_4_All_50_Redirect_Audit.csv")