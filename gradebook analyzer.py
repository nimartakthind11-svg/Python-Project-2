#NAME- NIMARTA KAUR THIND
#BATCH- BTECH CSE(DS) SEM -1
#ROLL NO- 2501420013

import csv
import statistics

def program():
    marks_dict={}

    print("\n-----------WELCOME TO GRADEBOOK ANALYZER MINI APP-----------")
    print("\nHOW DO YOU WANT TO ENTER THE DATA:\n 1. MANUAL ENTRY:\n 2. LOADING DATA FROM CSV FILE:")
   
    ch=int(input("enter your choice: "))
    if ch==1:
        while True:
            name=input("enter name of the student: ")
            marks=float(input("enter marks: "))
            marks_dict[name]=marks
            ch=input("do you want to add more? (yes/no):")
            if ch.lower()=="no":
                break
    elif ch==2:
        filename = input("Enter CSV filename with extension: ")
        with open(filename, "r") as file:
            data = csv.reader(file)
            next(data)  # it is used because it skips the  header if it exists
            for row in data:
                name, mark = row[0], float(row[1])
                marks_dict[name] = mark
            print("CSV file loaded successfully!")
    else:
        print("Invalid choice!")
    
    
    
    def calculate_average(marks_dict):
        total_sum=sum(marks_dict.values())
        total_values=len(marks_dict)
        return total_sum/total_values

    def calculate_median(marks_dict):    
        median= statistics.median(marks_dict.values())
        return median
    
    def find_max_score(marks_dict):    
        max_score= max(marks_dict.values())
        return max_score


    def find_min_score(marks_dict):    
        min_score=min(marks_dict.values())
        return min_score

    print("\n------ STATISTICAL ANALYSIS ------")
    print(f"Average Marks: {calculate_average(marks_dict)}")
    print(f"Median Marks : {calculate_median(marks_dict)}")
    print(f"Highest Score: {find_max_score(marks_dict)}")
    print(f"Lowest Score : {find_min_score(marks_dict)}")

    def assign_grades(marks_dict):    
        grades = {}  
        for name, mark in marks_dict.items():
            if mark >= 90:
                grade = 'A'
            elif mark >= 80:
                grade = 'B'
            elif mark >= 70:
                grade = 'C'
            elif mark >= 60:
                grade = 'D'
            else:
                grade = 'F'
    
            grades[name] = grade
        return grades
    
    grades = assign_grades(marks_dict)


    #counting grades
    grade_count = {'A': 0,'B': 0,'C': 0,'D': 0,'F': 0}
    for grade in grades.values():
        grade_count[grade] += 1

    print("\n------ GRADE DISTRIBUTION ------")
    for grade, count in grade_count.items():
        print(f"Grade {grade}: {count} student(s)")


    #making list of passed and failed students    

    passed_students = [name for name, score in marks_dict.items() if score >= 40]
    failed_students = [name for name, score in marks_dict.items() if score < 40]

    print("\n------ PASS/FAIL SUMMARY ------")
    print(f"Passed Students ({len(passed_students)}): {passed_students}")
    print(f"Failed Students ({len(failed_students)}): {failed_students}")  


    print("\n------ FINAL RESULTS ------")
    print("Name\t\tMarks\tGrade")
    print("----------------------------------")

    for name in marks_dict:
        print(f"{name}\t\t{marks_dict[name]}\t{grades[name]}")


while True:
    repeat = input("\nDo you want to run the analysis? (yes/no): ")
    if repeat.lower() == 'yes':
        program()
    elif repeat.lower() == 'no':
        print("Thank you for using GradeBook Analyzer!")
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
