import requests


def pay_bonuses(id, headers):

    url = f"https://api.prolific.com/api/v1/bulk-bonus-payments/{id}/pay/"

    response = requests.post(url, headers=headers)
    print(response.text)
    response_data = response.json()
    print(response_data)
    print("pay_bonuses", response.status_code)
