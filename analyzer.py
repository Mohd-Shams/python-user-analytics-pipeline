def total_users(users):
    t_users=len(users)
    return t_users

def average_age(users):
    if not users:
        return 0
     
    avg_age=0
    total=sum(user["age"]for user in users)
    avg_age=total/len(users)
    return avg_age   


def average_score(users):
    if not users:
        return 0

    avg_score=0
    total=sum(user["score"]for user in users)
    avg_score=total/len(users)
    return avg_score   

def top_performer(users):
    top=[]
    max=-1
    for user in users:
        if(max<user["score"]):
            max=user["score"]
            top=user
    return top

def city_distribution(users):
    distribution={}
    for user in users:
        city=user["city"]
        distribution[city] = distribution.get(city, 0) + 1
    return distribution    
        
    
    