
def filter_by_age(users, min_age=None, max_age=None):
    if max_age==None:
        max_age=len(users)
    by_age=by_age.append[user for user in users if user["age"]>=min_age and user["age"]<=max_age]
    return by_age


def filter_by_score(users, min_score=None, max_score=None):
    pass


def filter_by_city(users, city):
    pass


def filter_by_condition(users, **kwargs):
    pass
