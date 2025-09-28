import random
data=[
    {
        "name":"Srusti Jayanth Deshmukh",
        "follower_count":5,
        "description":"IAS",
        "country":"India"
    },
    {
        "name":"M.S Dhoni",
        "follower_count":4,
        "description":"Cricketer",
        "country":"India"
    },
    {
        "name":"Jhenny lectures",
        "follower_count":3,
        "description":"lecutrer",
        "country":"India"
    },
    {
        "name":"upasana",
        "follower_count":2,
        "description":"Enterpreneur",
        "country":"India"
    },
    {
    "name":"likhitha",
    "follower_count":1,
    "description":"Engineering_student",
    "country":"India"
    }
]
logo="VS"
score=0
def display_account(account):
    name=account["name"]
    description=account["description"]
    country=account["country"]
    return f"{name},a {description},from {country}"
def check_answer(guess,followers_1,followers_2):
    if followers_1<followers_2:
        if guess==1:
            return False
        else:
            return True
    else:
        if guess==1:
            return True
        else:
            return False
account_2=random.choice(data)
continue_flag=True
while continue_flag:
    account_1=account_2
    account_2=random.choice(data)
    while account_1==account_2:
        account_2=random.choice(data)
    print(f"compare 1:{display_account(account_1)}")
    print(logo)
    print(f"compare 1:{display_account(account_2)}")
    guess=int(input("who has more follower?Type 1 or 2:"))
    followers_count_1=account_1["follower_count"]
    followers_count_2=account_2["follower_count"]
    is_correct=check_answer(guess,followers_count_1,followers_count_2)
    if is_correct:
        score+=1
        print(f"you are right.your score is {score}")
    else: