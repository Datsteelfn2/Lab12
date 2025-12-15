# Program Name: Lab12.py
# Course: IT1114
# Student Name: Elhadj Diallo
# Assignment Number: Lab12
# Due Date:12/14/2025

def grade_to_number(grade):
    if grade == "A":
        return 100
    elif grade == "B":
        return 89
    elif grade == "C":
        return 79
    elif grade == "D":
        return 74
    elif grade == "F":
        return 69
    else:
        return 0
section_numbers=[
]
section_total=[
    
]
section_count=[]
file=open("grades.txt","r")

for i in file:
    i=i.strip()
    parts=i.split("\t")
    section=parts[1]
    score=grade_to_number(parts[2])

    if section in section_numbers: # to chekc if section already exists
        index=section_numbers.index(section)
        section_total[index]+=score
        section_count[index]+=1
    else: # add a ne w section
        section_numbers.append(section)
        section_total.append(score)
        section_count.append(1)
file.close()
for j in range(len(section_numbers)):
    average=section_total[j]/section_count[j]
    print(f"Section {section_numbers[j]}+ averahe {round(average,3)}")