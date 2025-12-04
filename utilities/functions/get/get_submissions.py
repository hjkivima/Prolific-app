import requests
from pprint import pformat
import os

from config import studies


def get_submissions(study_name, headers):

    study_id = studies[study_name]
    url = f"https://api.prolific.com/api/v1/studies/{study_id}/submissions/"
    response = requests.get(url, headers=headers)

    response_data = response.json().get("results", {})
    print("get_submissions", response.status_code)

    directory = f"studies/{study_name}"
    os.makedirs(directory, exist_ok=True)
    with open(f"{directory}/submissions.py", "w") as f:
        f.write(f"data = {pformat(response_data)}")
    print(f"written to {directory}/submissions.py")
