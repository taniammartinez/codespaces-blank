import csv
import json
import urllib.error
import urllib.request
from datetime import date, timedelta
# this is my sample file and today's date for the sample
FILE = "sample_contacts.csv"
TODAY = date(2026, 11, 17)


# Holiday check. Asks a free public API which days are public holidays.
def get_holidays(year, country="US"):
    url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/{country}"
    # if the holiday service has a problem, this says so, skips the holiday check, and keeps going
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            print("Status:", response.status)
            data = json.load(response)
    except urllib.error.HTTPError as error:
        print("The holiday service answered with status", error.code, "so the holiday check is skipped.")
        return {}
    except (urllib.error.URLError, TimeoutError):
        print("Could not reach the holiday service, so the holiday check is skipped.")
        return {}
    except ValueError:
        print("The answer was not the JSON we expected, so the holiday check is skipped.")
        return {}
    holidays = {}
    for item in data:
        if item["global"]:
            holidays[item["date"]] = item["name"]
    return holidays


def touch_by(last_touch, holidays):
    # 7 days after the last touch. On a weekend or holiday, go back to the workday before.
    day = last_touch + timedelta(days=7)
    while day.weekday() >= 5 or day.isoformat() in holidays:
        day = day - timedelta(days=1)
    return day


# these are empty boxes where I keep my counts, repeats and follow up list
counts = {}
seen = set()
rows_seen = set()
duplicates = []
skipped = 0
due = []
not_due = []
# this goes through my file one row at a time, cleans it up, and counts each stage
with open(FILE, newline="") as f:
    for row in csv.DictReader(f):
        name = row["first_name"].strip()
        company = row["company"].strip()
        stage = row["stage"].strip().title()
        if stage == "":
            skipped += 1
            continue
        key = (name.lower(), company.lower())
        if key in seen:
            duplicates.append(name + ", " + company)
        seen.add(key)
        row_key = key + (stage, row["last_activity"].strip())
        if row_key in rows_seen:
            continue
        rows_seen.add(row_key)
        counts[stage] = counts.get(stage, 0) + 1
        if stage in ("Outreach", "Connected"):
            # this checks my Outreach and Connected contacts and adds them to my follow up list if it has been 7 or more days
            last_touch = date.fromisoformat(row["last_activity"].strip())
            days = (TODAY - last_touch).days
            if days >= 7:
                due.append((days, name, company, stage))
            else:
                not_due.append((last_touch, name, company, stage))
# One call per run, above the part that prints the results.
holidays = get_holidays(2026)
# this shows my counts, the repeats to check, and who is due, oldest first
print("List made on:", TODAY)
print("Contacts per stage:")
for stage, number in counts.items():
    print(" ", stage, number)
print("Total contacts counted:", sum(counts.values()))
print("Skipped, no stage:", skipped)
print("Possible duplicates to check in GHL:", duplicates)
print("Due for a follow-up (7 or more days since the last touch), oldest first:")
for days, name, company, stage in sorted(due, reverse=True):
    print(" ", name, "at", company, "|", stage, "|", days, "days")
print("Not due yet, with a suggested touch-by date:")
# this shows each contact who is not due yet, with a touch by date that is never a weekend or a holiday
for last_touch, name, company, stage in sorted(not_due):
    print(" ", name, "at", company, "|", stage, "| touch by", touch_by(last_touch, holidays).strftime("%a %b %d"))