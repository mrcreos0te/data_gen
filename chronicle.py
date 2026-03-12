import requests
import os
import time

BASE = "https://chroniclingamerica.loc.gov"
OUTPUT_DIR = "chronicling_ocr"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# choose a newspaper (LCCN identifier)
LCCN = "sn83030214"   # example newspaper


def get_issues(lccn):
    url = f"{BASE}/lccn/{lccn}.json"
    r = requests.get(url)
    r.raise_for_status()
    return r.json()


def download_ocr(url, filepath):
    r = requests.get(url)
    r.raise_for_status()
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(r.text)


def process_issue(issue_url):
    r = requests.get(issue_url)
    r.raise_for_status()
    issue = r.json()

    for page in issue["pages"]:
        ocr_url = page["ocr"]
        page_id = page["sequence"]

        filename = os.path.join(
            OUTPUT_DIR,
            f"{issue['date_issued']}_page_{page_id}.txt"
        )

        print("Downloading:", ocr_url)

        try:
            download_ocr(ocr_url, filename)
            time.sleep(0.3)  # polite rate limiting
        except Exception as e:
            print("Failed:", e)


def main():
    data = get_issues(LCCN)

    issues = data.get("issues", [])
    print("Total issues:", len(issues))

    for issue in issues[:50]:  # limit for testing
        issue_json_url = issue["url"]
        process_issue(issue_json_url)


if __name__ == "__main__":
    main()