import requests
from pprint import pformat
import os

from config import studies


def get_study(study_name, headers):

    study_id = studies[study_name]
    url = f"https://api.prolific.com/api/v1/studies/{study_id}/"
    response = requests.get(url, headers=headers)

    response_data = response.json()
    print("get_study", response.status_code)

    directory = f"studies/{study_name}"
    os.makedirs(directory, exist_ok=True)
    with open(f"{directory}/study.py", "w") as f:
        f.write(f"data = {pformat(response_data)}")
    print(f"written to {directory}/study.py")
