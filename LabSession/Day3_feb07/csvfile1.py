import csv

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv","r") as f:
    r=csv.reader(f)
    for i in r:
        print(i)


import csv

d=[
["name","age","gender","address"],
["","","",""],
["Alice","29","F","London"],
["","","",""],
["Bob","41","M","Toronto"],
["","","",""],
["Charlie","35","M","Berlin"]
]

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerows(d)

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv","r") as f:
    r=csv.reader(f)
    for i in r:
        print(i)


import csv

new_data=[
["David","30","M","Sydney"],
["Emma","27","F","Tokyo"]
]

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv","a",newline="") as f:
    w=csv.writer(f)
    w.writerows(new_data)
