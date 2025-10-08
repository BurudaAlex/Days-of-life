import datetime

today = datetime.date.today()
a = int(input("Please write the Year of your birthday"))
b = int(input("Please write the month of your birthday"))
c = int(input("Please write the day of your birthday"))
birthday = datetime.date(a,b,c)
life = today - birthday
print(life.days)