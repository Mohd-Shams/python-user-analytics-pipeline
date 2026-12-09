from analyzer import (
    total_users,
    average_age,
    average_score,
    top_performer,
    city_distribution
)

def generate_report(users):

    total = total_users(users)
    age = average_age(users)
    score = average_score(users)
    top = top_performer(users)
    cities = city_distribution(users)

    report = f"""
    ========== USER ANALYTICS REPORT ==========

    Total users   : {total}
    Average age   : {age:.2f}
    Average score : {score:.2f}

    Top Performer:
    {top}

    Cities Distribution:
    {cities}
    """
    return report 
    