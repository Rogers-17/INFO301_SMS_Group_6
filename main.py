from models import Functions
from manager import SchoolManager

utils_functions = Functions()
schoolmanager = SchoolManager()


def main():
    utils_functions.load_data()
    while True:
        print("\n==============================")
        print("  SCHOOL MANAGEMENT SYSTEM")
        print("==============================")
        print("1. Student Management")
        print("2. Teacher Management")
        print("3. Subject Management")
        print("4. Grade Management")
        print("5. Enrollment System")
        print("6. Score Management")
        print("7. Reports & Summaries")
        print("8. Exit")

        main_choice = input("Select an option (1-8): ")

        if main_choice == "1":
            schoolmanager.student_management()
        elif main_choice == "2":
            schoolmanager.teacher_management()
        elif main_choice == "3":
            schoolmanager.subject_management()
        elif main_choice == "4":
            schoolmanager.grade_management()
        elif main_choice == "5":
            schoolmanager.enrollment_management()
        elif main_choice == "6":
            schoolmanager.score_management()
        elif main_choice == "7":
            schoolmanager.reports_summary()
        elif main_choice == "8":
            print("Exiting and saving data...")
            utils_functions.save_data()
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()