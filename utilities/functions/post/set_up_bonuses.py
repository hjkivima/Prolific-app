import requests


def set_up_bonuses(study_id, csv_bonuses, headers):

    url = "https://api.prolific.com/api/v1/submissions/bonus-payments/"

    bonuses = {
        "study_id": study_id,
        "csv_bonuses": csv_bonuses,
    }

    print(csv_bonuses)

    response = requests.post(url, headers=headers, json=bonuses)
    print(response.text)
    response_data = response.json()
    print(response_data)
    print("set_up_bonuses", response.status_code)
