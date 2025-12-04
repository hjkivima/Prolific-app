INSTRUCTIONS:
1.
  - Add a csv file of payments to the csv folder. Each row in that file should look like this:
    PROLIFIC_ID,amount to pay. There should be no header
  - Make sure this file only has strictly positive payments, and no payments of 0
2.
  - Add study_id to main.py
  - write the name of your csv file in:
    open("./csv/{add_filename_here_and_remove_the_brackets}", "r")
  - uncomment this line: set_up_bonuses(study_id, csv_bonuses, headers)
  - run main.py
  - add the id you get to here
    pay_bonuses("{add_id_here_and_remove_the_brackets}", headers)
  - uncomment this line and comment the set_up_bonuses lines and run main.py using "python3 main.py" on the command line