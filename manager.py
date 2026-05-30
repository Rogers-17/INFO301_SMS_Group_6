from models import Functions
utils_funcs = Functions()

class SchoolManager():
    @classmethod

    def student_management(self):
        print("\n--- Student Management ---")
        print("1. Add Student\n2. View All\n3. Search by ID\n4. Delete Student\n5. Update Student Info")
        choice = input("Select: ")
        if choice == "1":
            s_id = utils_funcs.get_numeric_input("Enter Student ID: ")
            if any(s['ID'] == s_id for s in utils_funcs.data["students"]):
                print("Error: ID already exists.")
                return
            name = utils_funcs.get_alpha_input("Enter Name: ")
            grade = utils_funcs.get_non_empty("Enter Grade Level (e.g., Grade 10): ")
            dob = utils_funcs.get_non_empty("Enter DOB (YYYY-MM-DD): ")
            gender = utils_funcs.get_alpha_input("Enter Gender: ")
            phone = utils_funcs.get_numeric_input("Enter Phone: ")
            utils_funcs.data["students"].append({"ID": s_id, "Name": name, "Grade": grade, "DOB": dob, "Gender": gender, "Phone": phone})
            utils_funcs.save_data()
            print("Student added successfully!")
        elif choice == "2":
            for s in utils_funcs.data["students"]:
                print(f"ID: {s['ID']} | Name: {s['Name']} | Grade: {s['Grade']}")
        elif choice == "3":
            s_id = utils_funcs.get_numeric_input("Enter Student ID to search: ")
            found = False
            for s in utils_funcs.data["students"]:
                if s['ID'] == s_id:
                    print(f"Found: {s}")
                    found = True
            if not found:
                print("Student not found.")
        elif choice == "4":
            s_id = utils_funcs.get_numeric_input("Enter ID to delete: ")
            utils_funcs.data["students"] = [s for s in utils_funcs.data["students"] if s['ID'] != s_id]
            utils_funcs.save_data()
            print("Record updated.")
        elif choice == "5":
            s_id = utils_funcs.get_numeric_input("Enter Student ID to update: ")
            for s in utils_funcs.data["students"]:
                if s['ID'] == s_id:
                    print(f"Current: {s}")
                    s['Name'] = utils_funcs.get_alpha_input("Enter Name: ")
                    s['Grade'] = utils_funcs.get_non_empty("Enter Grade Level (e.g., Grade 10): ")
                    s['DOB'] = utils_funcs.get_non_empty("Enter DOB (YYYY-MM-DD): ")
                    s['Gender'] = utils_funcs.get_alpha_input("Enter Gender: ")
                    s['Phone'] = utils_funcs.get_numeric_input("Enter Phone: ")
                    utils_funcs.save_data()
                    print("Student updated.")
                    break
            else:
                print("Student not found.")

    def teacher_management(self):
        
        print("\n--- Teacher Management ---")
        print("1. Add Teacher\n2. View All\n3. Search by ID\n4. Delete Teacher\n5. Update Teacher Info\n6. Assign Teacher to Grade")
        choice = input("Select: ")
        if choice == "1":
            t_id = utils_funcs.get_numeric_input("Enter Teacher ID: ")
            if any(t['ID'] == t_id for t in utils_funcs.data["teachers"]):
                print("Error: ID already exists.")
                return
            name = utils_funcs.get_alpha_input("Enter Name: ")
            qualification = utils_funcs.get_non_empty("Enter Qualification Level (e.g., BSC, MSC): ")
            dob = utils_funcs.get_non_empty("Enter DOB (YYYY-MM-DD): ")
            subjects = utils_funcs.get_non_empty("Enter Subjects (Science, Biology etc.): ")
            gender = utils_funcs.get_alpha_input("Enter Gender: ")
            phone = utils_funcs.get_numeric_input("Enter Phone: ")
            utils_funcs.data["teachers"].append({"ID": t_id, "Name": name, "Qualification": qualification, "Subjects": subjects, "DOB": dob, "Gender": gender, "Phone": phone, "Grades": []})
            utils_funcs.save_data()
            print("Teacher added successfully!")
        elif choice == "2":
            if not utils_funcs.data["teachers"]:
                print("Teachers not available")
            for t in utils_funcs.data["teachers"]:
                print(f"ID: {t['ID']} | Name: {t['Name']} | Qualification: {t['Qualification']} | Grades: {t.get('Grades', [])}")
        elif choice == "3":
            t_id = utils_funcs.get_numeric_input("Enter Teacher ID to search: ")
            found = False
            for t in utils_funcs.data["teachers"]:
                if t['ID'] == t_id:
                    print(f"Found: {t}")
                    found = True
            if not found:
                print("Teacher not found.")
        elif choice == "4":
            if not utils_funcs.data["teachers"]:
                print("Teachers not available")
            t_id = utils_funcs.get_numeric_input("Enter ID to delete: ")
            utils_funcs.data["teachers"] = [t for t in utils_funcs.data["teachers"] if t['ID'] != t_id]
            utils_funcs.save_data()
            print("Record updated.")
        elif choice == "5":
            t_id = utils_funcs.get_numeric_input("Enter Teacher ID to update: ")
            for t in utils_funcs.data["teachers"]:
                if t['ID'] == t_id:
                    print(f"Current: {t}")
                    t['Name'] = utils_funcs.get_alpha_input("Enter Name: ")
                    t['Qualification'] = utils_funcs.get_non_empty("Enter Qualification Level (e.g., BSC, MSC): ")
                    t['Subjects'] = utils_funcs.get_non_empty("Enter Subjects (Science, Biology etc.): ")
                    t['DOB'] = utils_funcs.get_non_empty("Enter DOB (YYYY-MM-DD): ")
                    t['Gender'] = utils_funcs.get_alpha_input("Enter Gender: ")
                    t['Phone'] = utils_funcs.get_numeric_input("Enter Phone: ")
                    utils_funcs.save_data()
                    print("Teacher updated.")
                    break
            else:
                print("Teacher not found.")
        elif choice == "6":
            t_id = utils_funcs.get_numeric_input("Enter Teacher ID to assign: ")
            grade = utils_funcs.get_non_empty("Enter Grade to assign: ")
            for t in utils_funcs.data["teachers"]:
                if t['ID'] == t_id:
                    if "Grades" not in t:
                        t["Grades"] = []
                    if grade not in t["Grades"]:
                        t["Grades"].append(grade)
                        utils_funcs.save_data()
                        print(f"Assigned grade {grade} to teacher {t['Name']}.")
                    else:
                        print("Teacher already assigned to this grade.")
                    break
            else:
                print("Teacher not found.")

    def enrollment_management(self):
        print("\n--- Enrollment System ---")
        print("1. Enroll Student\n2. View Enrollment History")
        choice = input("Select: ")
        if choice == "1":
            s_id = utils_funcs.get_numeric_input("Enter Student ID: ")
            grade_name = utils_funcs.get_non_empty("Enter Grade to enroll in: ")
            # Prevent duplicate enrollment
            if any(e['ID'] == s_id and e['Grade'] == grade_name for e in utils_funcs.data["enrollments"]):
                print("Student is already enrolled in this grade.")
            else:
                utils_funcs.data["enrollments"].append({"ID": s_id, "Grade": grade_name})
                utils_funcs.save_data()
                print("Enrollment successful.")
        elif choice == "2":
            s_id = utils_funcs.get_numeric_input("Enter Student ID to view history: ")
            history = [e for e in utils_funcs.data["enrollments"] if e['ID'] == s_id]
            if history:
                print(f"Enrollment history for student {s_id}:")
                for e in history:
                    print(f"- Grade: {e['Grade']}")
            else:
                print("No enrollment history found.")
        
    def reports_summary(self):
        print("\n--- Reports and Summaries ---")
        print(f"Total Students: {len(utils_funcs.data['students'])}")
        print(f"Total Teachers: {len(utils_funcs.data['teachers'])}")
        print(f"Total Subjects: {len(utils_funcs.data['subjects'])}")
        print("1. List students by grade\n2. Generate student report card\n3. View totals\n4. Back")
        choice = input("Select: ")
        if choice == "1":
            grade_filter = input("Enter Grade to list students: ")
            print(f"Students in {grade_filter}:")
            for s in utils_funcs.data["students"]:
                if s['Grade'].lower() == grade_filter.lower():
                    print(f"- {s['Name']} (ID: {s['ID']})")
        elif choice == "2":
            s_id = utils_funcs.get_numeric_input("Enter Student ID for report card: ")
            student = next((s for s in utils_funcs.data["students"] if s['ID'] == s_id), None)
            if not student:
                print("Student not found.")
                return
            print(f"Report Card for {student['Name']} (ID: {student['ID']})")
            scores = [sc for sc in utils_funcs.data["scores"] if sc['ID'] == s_id]
            if not scores:
                print("No scores found. (Dummy: All subjects set to 0)")
                for subj in utils_funcs.data["subjects"]:
                    print(f"{subj['Name']}: 0")
            else:
                for sc in scores:
                    print(f"Subject: {sc['Subject']} | Score: {sc['Score']}")
        elif choice == "3":
            print(f"Total Students: {len(utils_funcs.data['students'])}")
            print(f"Total Teachers: {len(utils_funcs.data['teachers'])}")
            print(f"Total Subjects: {len(utils_funcs.data['subjects'])}")
        else:
            print("Returning to main menu.")
        
    def subject_management(self):
        print("\n--- Subject Management ---")
        print("1. Add Subject\n2. View All\n3. Assign to Grade")
        choice = input("Select: ")
        if choice == "1":
            name = utils_funcs.get_non_empty("Enter Subject Name: ")
            if any(subj['Name'].lower() == name.lower() for subj in utils_funcs.data["subjects"]):
                print("Subject already exists.")
                return
            utils_funcs.data["subjects"].append({"Name": name, "Grades": []})
            utils_funcs.save_data()
            print("Subject added.")
        elif choice == "2":
            for subj in utils_funcs.data["subjects"]:
                print(f"Subject: {subj['Name']} | Grades: {subj.get('Grades', [])}")
        elif choice == "3":
            name = utils_funcs.get_non_empty("Enter Subject Name: ")
            grade = utils_funcs.get_non_empty("Enter Grade to assign: ")
            for subj in utils_funcs.data["subjects"]:
                if subj['Name'].lower() == name.lower():
                    if "Grades" not in subj:
                        subj["Grades"] = []
                    if grade not in subj["Grades"]:
                        subj["Grades"].append(grade)
                        utils_funcs.save_data()
                        print(f"Assigned subject {name} to grade {grade}.")
                    else:
                        print("Subject already assigned to this grade.")
                    break
            else:
                print("Subject not found.")
    
    def grade_management(self):
        print("\n--- Grade Management ---")
        print("1. Add Grade\n2. View All\n3. Update Grade\n4. Delete Grade")
        choice = input("Select: ")
        if choice == "1":
            name = utils_funcs.get_non_empty("Enter Grade Name: ")
            if any(g['Name'].lower() == name.lower() for g in utils_funcs.data["grades"]):
                print("Grade already exists.")
                return
            utils_funcs.data["grades"].append({"Name": name})
            utils_funcs.save_data()
            print("Grade added.")
        elif choice == "2":
            for g in utils_funcs.data["grades"]:
                print(f"Grade: {g['Name']}")
        elif choice == "3":
            old_name = utils_funcs.get_non_empty("Enter Grade Name to update: ")
            for g in utils_funcs.data["grades"]:
                if g['Name'].lower() == old_name.lower():
                    new_name = utils_funcs.get_non_empty("Enter new Grade Name: ")
                    g['Name'] = new_name
                    utils_funcs.save_data()
                    print("Grade updated.")
                    break
            else:
                print("Grade not found.")
        elif choice == "4":
            name = utils_funcs.get_non_empty("Enter Grade Name to delete: ")
            utils_funcs.data["grades"] = [g for g in utils_funcs.data["grades"] if g['Name'].lower() != name.lower()]
            utils_funcs.save_data()
            print("Grade deleted.")
    
    def score_management(self):
        print("\n--- Score Management ---")
        print("1. View All Scores\n2. View Scores for Student\n3. View Scores for Teacher\n4. Add/Update Score")
        choice = input("Select: ")
        if choice == "1":
            for sc in utils_funcs.data["scores"]:
                print(f"Student ID: {sc['ID']} | Subject: {sc['Subject']} | Score: {sc['Score']} | Teacher: {sc.get('Teacher', 'N/A')}")
        elif choice == "2":
            s_id = utils_funcs.get_numeric_input("Enter Student ID: ")
            found = False
            for sc in utils_funcs.data["scores"]:
                if sc['ID'] == s_id:
                    print(f"Subject: {sc['Subject']} | Score: {sc['Score']} | Teacher: {sc.get('Teacher', 'N/A')}")
                    found = True
            if not found:
                print("No scores found for this student.")
        elif choice == "3":
            t_id = utils_funcs.get_numeric_input("Enter Teacher ID: ")
            found = False
            for sc in utils_funcs.data["scores"]:
                if sc.get('Teacher') == t_id:
                    print(f"Student ID: {sc['ID']} | Subject: {sc['Subject']} | Score: {sc['Score']}")
                    found = True
            if not found:
                print("No scores found for this teacher.")
        elif choice == "4":
            s_id = utils_funcs.get_numeric_input("Enter Student ID: ")
            subject = utils_funcs.get_non_empty("Enter Subject: ")
            score = utils_funcs.get_numeric_input("Enter Score: ")
            teacher = utils_funcs.get_numeric_input("Enter Teacher ID: ")
            # Check if score exists, update if so
            for sc in utils_funcs.data["scores"]:
                if sc['ID'] == s_id and sc['Subject'].lower() == subject.lower():
                    sc['Score'] = score
                    sc['Teacher'] = teacher
                    utils_funcs.save_data()
                    print("Score updated.")
                    break
            else:
                utils_funcs.data["scores"].append({"ID": s_id, "Subject": subject, "Score": score, "Teacher": teacher})
                utils_funcs.save_data()
                print("Score added.")
