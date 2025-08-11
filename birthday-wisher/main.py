import pandas as pand
import random as rand
import datetime as dt
import smtplib as plib

all_bdays = pand.read_csv("birthdays.csv")
birthdays = all_bdays.to_dict(orient="records")
now = dt.datetime.now()
now_day = now.day
now_month = now.month
now_year = now.year


for i in birthdays:
    month = i["Month"]
    day = i["Day"]
    if (now_day, now_month) == (day, month):
        bday_month = month
        bday_day = day
        bday_name = i["Name"]
        bday_email = i["Email"]
        bday_dob = i["Year"]


let_one = open("./letter_templates/letter_1.txt")
let_two = open("./letter_templates/letter_2.txt")
let_three = open("./letter_templates/letter_3.txt")
letters = [let_one, let_two, let_three]
#Take the letter, read it and replace the [NAME] to the bday_name on one line to save creating more variables.
if bday_name != "":
    picked_let = rand.choice(letters).read().replace("[NAME]", bday_name)


my_gmail = "lukeemailtest08@gmail.com"
password = "tzrl xkmj aypg dfyf"
with plib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(user=my_gmail, password=password)
    if picked_let != "":
        age = now_year - bday_dob
        connection.sendmail(from_addr=my_gmail, to_addrs=bday_email, msg=f"Subject:HappyBirthday! You are now {age}!\n\n{picked_let}")
