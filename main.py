import json
from pipeline import pipeline

with open("data.json","r") as file:
    data=json.load(file)
users=data["users"]

choice=int(input("Enter choice 1=json,2=text and 3=both : "))

valid_users, invalid_users = pipeline(users,choice)
