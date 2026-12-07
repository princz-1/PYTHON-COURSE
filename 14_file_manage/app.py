# Student Management System - Using functional approch -> Use Persistent Storage i.e Save Data to Disk i.e file JSON

# Menu Based System -> In future, if you learn Full Stack, Replace menus with UI Elements Like Buttons

# System Setup -> READ ONLY(Tuple)
# system_info = ("Digital Tech"," Student Management System", "V1")

STUDENT_INFO = ("Digital Tech", "Student Management System", "V1")

ADMIN_INFO = ("+91 8690914465", "admin@gmail.com")

# Display System Information
print("="*50)
print(f"        Welcome To {STUDENT_INFO[0]}")
print(f"       {STUDENT_INFO[1]}")
print(f"        Application Version: {STUDENT_INFO[-1]}") 
print("="*50)



# STUDENTS = {
#     "101" : {
#         "name": "Prince",
#         "scores": [90,80,70],
#         "Skills": {"python", "ai"}
#     },

#     "102" : {
#             "name": "Shubh",
#             "scores": [95,85,75],
#             "Skills": {"Java", "SQL"}
#      },
# }

# Importing Utitlites Needs
import json,os 


# File to Store Data
FILE_NAME = "students.json"

# STUDENTS = {}


# Read / Load Students Data From File 
def load_students():
     if os.path.exists(FILE_NAME):
          with open(FILE_NAME, 'r') as file_data:
               return json.load(file_data)
     else:
          return {}

# Write Student Data
def save_students():
    #  TypeError: Object of type set is not JSON serializable
    # This Error Came, as JSON doesn't have set data type 
    # To fix above issue - convert python set to List (Using Casting)
    #{'102':{'name':'Prince', 'scores':[90,80,70], 'skills':{'cloud'}}}

    json_data_fix ={
         sid :{
            "name": data['name'],
            "Scores": data['scores'],
            "Skills": list(data['skills'])          
         }
         for sid, data in STUDENTS.items()
    }

    with open(FILE_NAME,'w') as file_data:
     json.dump(json_data_fix,file_data,indent=4)

# Set Students details 
STUDENTS = load_students()

#Add student Function
def add_student():
     # Create Student 
            print("="*30)
            print("     Adding Student")
            print("="*30)
    
            STUDENT_ID = input("Enter Your ID: ")
    
            if STUDENT_ID in STUDENTS:
                print(f"OOPS!! Student ID {STUDENT_ID} Already Exists")
            else:
                NAME = input("Enter Your Name: ").title()
                SCORES = []
                while True:
                    SCORES_INPUT = input("Enter Your Scores or type done: ")
                    if SCORES_INPUT == "done":
                        break
                    if SCORES_INPUT.isdigit():
                        SCORES_INPUT = int(SCORES_INPUT)
                        if 0 <= SCORES_INPUT <= 100:
                         SCORES.append(SCORES_INPUT)
                        else:
                            print("Invalid Score, Score Should Be (0-100) Only")
    
                    else:
                        print("Invalid Score, Only Digits Allowed")
    
            SKILLS = set()
            while True:
                    SKILLS_INPUT = input("Enter Skill or Type done: ")
                    if SKILLS_INPUT == "done":
                        break
                    else:
                        SKILLS.add(SKILLS_INPUT)
    
            print(STUDENTS) # Before Adding 
    
            print("==========Student Added==========")
    
            STUDENTS[STUDENT_ID] = {
                "name": NAME,
                "scores": SCORES,
                "skills": SKILLS
            }
    
            print(STUDENTS) # After Adding i.e For Confirmation

            save_students()# Write Student To JSON File



#Update student Function
def update_student():
    # Update Student 
            print("="*30)
            print("     Updating Student")
            print("="*30)
    
            STUDENT_ID = input("Enter Your ID: ")
    
            if STUDENT_ID in STUDENTS:
                NEW_NAME = input("Enter Your new Name to Update: ").title()
                STUDENTS[STUDENT_ID]['name'] = NEW_NAME
                print("="*30)
                print(f"Student ID {STUDENT_ID} Updated")
                print("="*30)
            else:
                print("="*30)
                print(f"OOPS!!! Student ID {STUDENT_ID} Doesn't Exists")
                print("="*30)
    
            print(STUDENTS) # After Updating i.e For Confirmation
            save_students()# Write Student To JSON File

#Delete student Function
def Delete_student():
     # Delete Student
            print("="*30)
            print("     Deleting Student")
            print("="*30)
    
            STUDENT_ID = input("Enter Your ID: ")
            if STUDENT_ID in STUDENTS:
                STUDENTS.pop(STUDENT_ID)
    
                print("="*30)
                print(f"Student ID {STUDENT_ID} Deleted")
                print("="*30)
            else:
                print("="*30)
                print(f"OOPS!!! Student ID {STUDENT_ID} Doesn't Exists")
                print("="*30)
    
            save_students()# Write Student To JSON File
            print(STUDENTS) # After Deleting i.e For Confirmation

#Read student Function
def read_student():
    # Reading Student
            print("="*30)
            print("     Reading Student")
            print("="*30)
    
            STUDENT_ID = input("Enter Your ID: ")
    
            if STUDENT_ID in STUDENTS:
                #{'102':{'name':'Prince', 'scores':[90,80,70], 'skills':{'cloud'}}}
                DATA = STUDENTS[STUDENT_ID] #Assuming student_id is 102 {'102':{'name':'Prince', 'scores':[90,80,70], 'skills':{'cloud'}}}
                # ID is already in student_id 
                # data = {'name':'Prince', 'scores':[90,80,70], 'skills':{'cloud'}}
                NAME = DATA['name']
                SCORES = DATA['scores'] # All Scores
    
                # Average Score - TOTAL_SCORE / COUNT_SCORES
                average_score = sum(SCORES) / len(SCORES)
    
                #Higest Score [90, 80, 70] - 70 
                high_score = max(SCORES)
    
                # Lowest Score [90, 80, 70] - 70
                low_score = min(SCORES) # 90
    
                SKILLS = DATA['skills']
                # Skills Count
                skill_count = len(SKILLS)
    
                # Displaying Student Information
                print("="*30)
                print("     Student Information")
                print("="*30)
    
                print(f"Student ID: {STUDENT_ID}")
                print(f"Student Name: {NAME}")
                print(f"All Scores: {SCORES}")
                print(f"Avarage Score: {average_score}")
    
                print(f"Highest Score: {high_score}")
                print(f"Lowest Score: {low_score}")
                print(f"All Skills: {SKILLS}")
                print(f"Skills Count: {skill_count}")
    
            else:
                print("="*30)
                print(f"OOPS!!! Student ID {STUDENT_ID} Doesn't Exist")
                print("="*30)



#Search student Function
def search_student():
     print("=" * 30)
     print("        Searching Student")
     print("=" * 30)

     skill_to_search = input("Enter Skill to search :") #python , ai , java 
     filtered_student = list(filter((lambda student_id: skill_to_search in STUDENTS[student_id]['skills']),STUDENTS))
    #  print(filtered_student)

     if filtered_student:
          print("=" * 50)
          print(f"Student with Skills {skill_to_search}")
          print("=" * 50)
          for student_id in filtered_student:
            print(f"Student ID {student_id} - Student Name : {STUDENTS[student_id]['name']}")
     else:
          print("=" * 50)
          print(f"Student with Skills {skill_to_search} Not Found   ")
          print("=" * 50)
          
#Exit student Function
def exit_student():
    # Exit Application
            print("="*30)
            print("     Exiting Application")
            print("="*30)
            # Display System Info
            print("="*50)
            print(f"        Admin Contact Number - {ADMIN_INFO[0]}")
            print(f"        Admin Email ID - {ADMIN_INFO[-1]}")
            print("="*50)
            

# Build Menu Based System for different CRUD Operations

while True:
    print("Choose an Option: ")
    print("1 - Create Student")
    print("2 - Update Student")
    print("3 - Delete Student")
    print("4 - Read Student")
    print("5 - Search Student")
    print("6 - Exit Application")

    CHOICE = input("Enter Your Choice (1-5): ")

    if CHOICE == "1":
       add_student()
       
    elif CHOICE == "2":
        update_student()

    elif CHOICE == "3":
        Delete_student()
       
    elif CHOICE == "4":
        read_student()

    elif CHOICE == "5":
        search_student()

    elif CHOICE == "6":
        exit_student()
        break
    else:
        # Invalid Choice
        print("="*30)
        print("     Invalid Option Seleted, Use Only (1-5)")
        print("="*30)


