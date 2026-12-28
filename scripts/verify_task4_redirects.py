import csv
import urllib.request
import urllib.error
import urllib.parse

BASE = "https://oak-elm-organic-recovery-git-task-4-deployment-bushrayousafwork.vercel.app"
LOG = "evidence/task-4/Task_4_19_Mitigated_URL_Decision_Log.csv"
OUTPUT = "evidence/task-4/Task_4_19_Redirect_Verification.csv"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect)

with open(LOG, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

results = []

for row in rows:
    old = urllib.parse.urlsplit(row["Legacy URL"])
    source = BASE + old.path
    if old.query:
        source += "?" + old.query

    expected = row["Mapped Destination"].rstrip("/") or "/"

    try:
        response = opener.open(source)
        redirect_status = response.status
        location = ""
    except urllib.error.HTTPError as e:
        redirect_status = e.code
        location = e.headers.get("Location", "")

    actual_url = urllib.parse.urljoin(source, location) if location else ""
    actual_path = urllib.parse.urlsplit(actual_url).path.rstrip("/") or "/" if actual_url else ""

    destination_status = "Not checked"
    if actual_path == expected:
        try:
            destination_status = urllib.request.urlopen(actual_url).status
        except urllib.error.HTTPError as e:
            destination_status = e.code
        except Exception as e:
            destination_status = str(e)

    result = (
        "PASS"
        if redirect_status in (301, 302, 307, 308)
        and actual_path == expected
        and destination_status == 200
        else "CHECK"
    )

    results.append({
        "Legacy URL": source,
        "Redirect Status": redirect_status,
        "Redirect Location": location,
        "Expected Destination": expected,
        "Actual Destination": actual_path,
        "Destination HTTP Status": destination_status,
        "Result": result
    })

with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("TOTAL:", len(results))
print("PASS:", sum(r["Result"] == "PASS" for r in results))
print("CHECK:", sum(r["Result"] == "CHECK" for r in results))
print("REPORT:", OUTPUT)