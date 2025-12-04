import requests

from pprint import pformat


def get_studies(headers):

    url = "https://api.prolific.com/api/v1/studies/"

    response = requests.get(url, headers=headers)
    print(response.text)
    response_data = response.json()
    print("get_studies", response.status_code)
    result = response_data
