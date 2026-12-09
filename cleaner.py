import json
def data_cleaner(users):
    
    for user in users:
        user["name"]=user["name"].strip().title()
    return users
  
    
def remove_duplicate(users):
    set_users=set()
    unique_users=[]
    
    for user in users:
        t=tuple(value for key , value in user.items() if key!="id")
        if t not in set_users:
            set_users.add(t)
            unique_users.append(user)

    return unique_users
def validate(users):
    valid_users = []
    invalid_users = []

    for user in users:

        if not all(key in user for key in ["id", "name", "age", "score", "city"]):
            invalid_users.append(user)

        elif not isinstance(user["name"], str) or not user["name"].strip():
            invalid_users.append(user)

        elif not isinstance(user["age"], int) or isinstance(user["age"], bool) or user["age"] <= 0:
            invalid_users.append(user)

        elif not isinstance(user["score"], (int, float)) or isinstance(user["score"], bool) or not 0 <= user["score"] <= 100:
            invalid_users.append(user)

        elif not isinstance(user["city"], str) or not user["city"].strip():
            invalid_users.append(user)

        else:
            valid_users.append(user)

    return valid_users, invalid_users



def generator(users):
    for user in users:
        yield user  
    