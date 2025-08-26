from  datetime import date
date1=date(2024,5,1)
date2=date(2024,4,1)

days_between= abs((date1-date2).days)
print("number of days between : ",days_between)