import json
from cleaner import(
    data_cleaner,
    validate,
    remove_duplicate
)
from analyzer import (
    total_users,
    average_age,
    average_score,
    top_performer,
    city_distribution
)


from report import generate_report
def pipeline(users,choice,**kwargs):
    normalize =kwargs.get("normalize_names",True)
    remove_dup=kwargs.get("remove_duplicates",True)

    if normalize:
        users=data_cleaner(users)

    valid_users,invalid_users = validate(users) 

    if remove_dup:
        valid_users=remove_duplicate(valid_users)

    report=generate_report(valid_users)

    total = total_users(valid_users)
    age = average_age(valid_users)
    score = average_score(valid_users)
    top = top_performer(valid_users)
    cities = city_distribution(valid_users)
    print(report)



    data = {
    "total_users": total,
    "average_age": age,
    "average_score": score,
    "top_performer": top,
    "city_distribution": cities
    }

    if choice ==1:
        with open("report.json","w") as file:
            json.dump(data,file,indent=4)
    elif choice==2:
        with open("report.txt","w") as file:
           file.write(report)
    elif choice== 3:
        with open("report.json","w") as file:
            json.dump(data,file,indent=4)
        with open("report.txt","w") as file:
            file.write(report)   
    else:
        print("invalid choice")   
    return valid_users,invalid_users