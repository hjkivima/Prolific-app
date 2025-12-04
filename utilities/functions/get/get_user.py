import requests

from pprint import pformat


def get_user(headers):

    url = "https://api.prolific.com/api/v1/users/me/"

    response = requests.get(url, headers=headers)
    print(response.text)
    response_data = response.json()
    print("get_user", response.status_code)
    result = response_data
