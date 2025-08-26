import datetime
today=datetime.date.today()
print("Next five days starting today :")
for i in range(5):
    print(today+datetime.timedelta(days=i))
