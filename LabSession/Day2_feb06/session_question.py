# 1.Write a Python program to sort a list of tuples using Lambda

a=[(2,5),(1,2),(4,1),(3,3)]
res=sorted(a,key=lambda x:x[1])
print("Sorted:",res)



# 2.Write a Python program to extract year, month, date and time using Lambda.

from datetime import datetime

d=datetime.now()

get_year=lambda x:x.year
get_month=lambda x:x.month
get_day=lambda x:x.day
get_time=lambda x:x.time()

print("Year:",get_year(d))
print("Month:",get_month(d))
print("Date:",get_day(d))
print("Time:",get_time(d))



# 3.Write a Python script to concatenate the following dictionaries to create a new one.

d1={"a":1,"b":2}
d2={"c":3,"d":4}
d3={"e":5}

res={**d1,**d2,**d3}

print("Merged:",res)
