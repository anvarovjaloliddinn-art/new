import json
with open("students.json","r",encoding="utf-8") as f:
    data=json.load(f)
for student in data:
    print(f"{student['name']}-{student['age']}-{", ".join(student['courses'])}")
print("\n\n---Python oqidiganla----\n\n")
for student in data:    
    for course in student['courses']:
        if course=='Python':

            print(f"{student['name']}-{student['age']}-{", ".join(student['courses'])}")
print("\n---kursda nechta odam borligi--- \n")    
new={}
for student in data:
    for course in student['courses']:
        if course in new:
            new[course]+=1
        else:
            new[course]=1
for c, k in new.items():
    print(f"{c} kursida {k} ta oquvchi bor")           