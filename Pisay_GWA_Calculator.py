
'''
Pisay GWA Calculator Grade 8 ver. 1
Created by: Leouigi Kyle R. Placido
This program is licensed according to the MIT license

Assuming the following units of each subject:

es = 1.0
math2a = 1.0
math2b = 1.0
english = 1.3
bio = 1.0
chem = 1.0
physics = 1.0
valed = 0.7
filipino = 1.0
cs = 1.0
adtech = 1.0
pehm = 1.0
socsci = 1.0

total_units = 12.0
'''

# Program start

print("---Pisay GWA Calculator for Grade 8---")
print("Assuming VALED is 'Complete'")

grade_weight = 0
subjects = ["Math 2A","Math 2B","Biology","Chemistry","Physics","Filipino","Earth Scicence",
            "Social Science","Computer Science","ADTECH","PEHM","English"]

print(" Enter GWA for the following: ")
for subject in subjects:

    #Input loop
    while True:
        try:
            subject_grade = input(f"{subject}: ")
            subject_grade = round(float(subject_grade),2)

            if subject_grade > 5.0 or subject_grade < 1.0:
                raise ValueError("Grade must be between 5.0 and 1.0")
            break
        
        except ValueError as e:
            if "between 1.0 and 5.0" in str(e):
                print(f" Invalid input: {e}")
            else:
                print(" Invalid input: Please enter a valid numerical grade.")
            continue
    if subject == "English":
        grade_weight += subject_grade*1.3
    else:
        grade_weight += subject_grade*1.0

weighted_average = grade_weight + 1.0 * 0.7

gwa = round(weighted_average / 13.0, 2)

print(f"Tentative GWA: {gwa}")
print("Note: all the subject GWAs may be transmuted")
print("Press enter to exit...")






