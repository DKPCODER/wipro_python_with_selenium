import xml.etree.ElementTree as ET



tree=ET.parse(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\data.xml")
root=tree.getroot()

print("Root:",root.tag)
print()
for employee in root.findall("employee"):
    emp_id=employee.get("id")
    print(emp_id)

    emp_name=employee.find("name").text
    print(emp_name)

for emp in root.findall("employee"):
    print("ID:",emp.get("id"))
    print("Name:",emp.find("name").text)
    print("Role:",emp.find("role").text)
    print("Experience:",emp.find("experience").text)
    print()

import xml.etree.ElementTree as ET

root=ET.Element("employees")

emp1=ET.SubElement(root,"employee",{"id":"101"})
ET.SubElement(emp1,"name").text="Harsha"
ET.SubElement(emp1,"role").text="Tester"
ET.SubElement(emp1,"experience").text="5"

emp2=ET.SubElement(root,"employee",{"id":"102"})
ET.SubElement(emp2,"name").text="Amit"
ET.SubElement(emp2,"role").text="Developer"
ET.SubElement(emp2,"experience").text="3"

tree=ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\data.xml",
           encoding="utf-8",
           xml_declaration=True)

print("XML Created")
for emp in root.findall("employee"):
    if emp.get("id")=="101":
        emp.find("role").text="Lead Tester"

    if emp.get("id")=="102":
        emp.find("experience").text="4"

tree.write(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\data.xml",
           encoding="utf-8",
           xml_declaration=True)

print("Partial Update Done")
