import random
def  random_date():
    year=random.randint(2024,2025)
    month=random.randint(1,12)
    day=random.randint(1,31)
    print("random date",day,"/",month,"/",year)
random_date()