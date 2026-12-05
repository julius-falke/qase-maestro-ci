import sys
import xml.etree.ElementTree as ET
import re
import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timezone


def maestro_status_to_qase(status):
    match status:
        case "SUCCESS":
            return "passed"
        case "ERROR":
            return "failed"
        case "WARNING":
            return "blocked"
        case "CANCELED":
            return "failed"
        case "STOPPED":
            return "failed"
        case "SKIPPED":
            return "skipped"
        case _:
            return "failed"


def post_to_qase(url, payload, headers):
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        sys.stderr.write(f"Error: {e}\n{response.text}\n")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        sys.stderr.write(f"Error: {e}\n")
        sys.exit(1)
    response_json = response.json()
    if not response_json.get("status"):
        sys.stderr.write(f"status: False\n{response.text}\n")
        sys.exit(1)
    print(response.text)
    return response_json


load_dotenv()
qase_token = os.environ.get("QASE_API_TOKEN")
github_run_number = os.environ.get("GITHUB_RUN_NUMBER", "lokal")
run_datetime = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
project_code = "QMC"
cases = {}

if not qase_token:
    sys.stderr.write("Error: Qase token missing. Please check QASE_API_TOKEN.\n")
    sys.exit(1)

if len(sys.argv) < 2:
    print("Path of report is missing")
    sys.exit(1)

report_path = sys.argv[1]

report = ET.parse(report_path)

for elem in report.iter("testcase"):
    flow_name = elem.get("name", "no_name")
    id_match = re.search(rf"^{project_code}-(\d+)", flow_name)
    if id_match:
        case_key = project_code + "-" + id_match.group(1)
        if case_key in cases:
            print(flow_name + " same as: " + case_key + " in name")
            sys.stderr.write("Error: duplication of case keys.\n")
            sys.exit(1)
        else:
            cases[case_key] = {
                "case_id": int(id_match.group(1)),
                "status": maestro_status_to_qase(elem.get("status", "no_status")),
            }
    else:
        print("Flawed case name: " + flow_name)

if not cases:
    sys.stderr.write("No flows match the schema.\n")
    sys.exit(1)

cases_payload = {"results": list(cases.values())}

headers = {"accept": "application/json", "token": qase_token}
run_payload = {
    "title": f"github_run: {github_run_number}, DateTime: UTC {run_datetime}",
    "cases": [value["case_id"] for value in cases.values()],
}

test_run_response = post_to_qase(
    f"https://api.qase.io/v1/run/{project_code}", run_payload, headers
)

run_id = test_run_response["result"]["id"]

post_to_qase(
    f"https://api.qase.io/v1/result/{project_code}/{run_id}/bulk",
    cases_payload,
    headers,
)

post_to_qase(
    f"https://api.qase.io/v1/run/{project_code}/{run_id}/complete", None, headers
)
