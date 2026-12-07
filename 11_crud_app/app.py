# Student Management System 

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

STUDENTS = {}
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

# Build Menu Based System for different CRUD Operations

while True:
    print("Choose an Option: ")
    print("1 - Create Student")
    print("2 - Update Student")
    print("3 - Delete Student")
    print("4 - Read Student")
    print("5 - Exit Application")

    CHOICE = input("Enter Your Choice (1-5): ")

    if CHOICE == "1":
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

    elif CHOICE == "2":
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

    elif CHOICE == "3":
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

        print(STUDENTS) # After Deleting i.e For Confirmation
    elif CHOICE == "4":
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

            # Average Score 
            TOTAL_SCORE = 0 # 90+80+70
            COUNT_SCORES = 0 # 1+1+1

            for score in SCORES:
                TOTAL_SCORE += score
                COUNT_SCORES += 1

            average_score = TOTAL_SCORE / COUNT_SCORES

            #Higest Score [90, 80, 70] - 70 
            high_score = SCORES[0] # 90

            for score in SCORES:
                if score > high_score:
                    high_score = score

            # Lowest Score [90, 80, 70] - 70
            low_score = SCORES[0] # 90

            for score in SCORES:
                if score < low_score:
                    low_score = score

            # Skills Count
            skill_count = 0
            for skill in SKILLS:
                skill_count += 1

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

    elif CHOICE == "5":
        # Exit Application
        print("="*30)
        print("     Exiting Application")
        print("="*30)
        # Display System Info
        print("="*50)
        print(f"        Admin Contact Number - {ADMIN_INFO[0]}")
        print(f"        Admin Email ID - {ADMIN_INFO[-1]}")
        print("="*50)
        break
    else:
        # Invalid Choice
        print("="*30)
        print("     Invalid Option Seleted, Use Only (1-5)")
        print("="*30)


