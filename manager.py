
from models import Functions


utils_funcs = Functions()

class SchoolManager():
    @classmethod

    def student_management(self):
        print("\n--- Student Management ---")
        print("1. Add Student\n2. View All\n3. Search by ID\n4. Delete Student")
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

        elif choice == "4":
            s_id = utils_funcs.get_numeric_input("Enter ID to delete: ")
            utils_funcs.data["students"] = [s for s in utils_funcs.data["students"] if s['ID'] != s_id]
            utils_funcs.save_data()
            print("Record updated.")

    def teacher_management(self):
        print("\n--- Teacher Management ---")
        print("1. Add Teacher\n2. View All\n3. Search by ID\n4. Delete Teacher")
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
            
            utils_funcs.data["teachers"].append({"ID": t_id, "Name": name, "Qualification": qualification, "Subjects": subjects, "DOB": dob, "Gender": gender, "Phone": phone})
            utils_funcs.save_data()
            print("Teacher added successfully!")

        elif choice == "2":
            if not utils_funcs.data["teachers"]:
                print("Teachers not available")
            for t in utils_funcs.data["teachers"]:
                print(f"ID: {t['ID']} | Name: {t['Name']} | Qualification: {t['Qualification']}")

        elif choice == "3":
            print("This feature is coming soon!!")

        elif choice == "4":
            if not utils_funcs.data["teachers"]:
                print("Teachers not available")
            t_id = utils_funcs.get_numeric_input("Enter ID to delete: ")
            utils_funcs.data["teachers"] = [t for t in utils_funcs.data["teachers"] if t['ID'] != t_id]
            utils_funcs.save_data()
            print("Record updated.")



