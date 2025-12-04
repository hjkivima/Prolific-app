# 1. run "source .venv/bin/activate" in the command line
# 2. add payment file to csv folder. leave 0's out. add to "with open("./csv/Payments_beliefs_of_bias_3_12.csv","
# 3. copy the study id from prolific to study_id =
# 4. comment out "pay_bonuses" and run set_up_bonuses only
# 5. now you should like get an id
# 6. copy id to pay_bonuses
# run again

from utilities.functions.get.get_user import get_user
from utilities.functions.get.get_studies import get_studies
from utilities.functions.get.get_study import get_study
from utilities.functions.get.get_submissions import get_submissions

from utilities.functions.post.set_up_bonuses import set_up_bonuses
from utilities.functions.post.pay_bonuses import pay_bonuses

from dotenv import load_dotenv
import os

load_dotenv()

API_TOKEN = os.environ.get("API_TOKEN")

headers = {
    "Authorization": f"Token {API_TOKEN}",
}


def main():
    # get_user(headers)
    # get_studies(headers)

    # get_study("UNIVERSAL_DISAPPROVAL", headers)
    # get_submissions("UNIVERSAL_DISAPPROVAL", headers)

    study_id = "68e04abbc31f089b62d23e34"  # 1
    with open("./csv/Payments_Disability_Beliefs_10_07_2025.csv", "r") as file:  # 2
        csv_bonuses = file.read()

    # run set_up_bonuses, copy the id and paste to the pay_bonuses function
    # set_up_bonuses(study_id, csv_bonuses, headers)  # 3
    pay_bonuses("6902913ea04f4ac0d4da4787", headers)


if __name__ == "__main__":
    main()
