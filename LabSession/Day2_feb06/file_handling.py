import json

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\employ.json","r") as f:
    data=json.load(f)

print(data)



with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\data.json","r") as fi:
    data=json.load(fi)

data["education"]["cgpa"]=9.0

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\data.json","w") as f:
    json.dump(data,f,indent=4)

