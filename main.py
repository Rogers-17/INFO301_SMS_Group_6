
def main():
    # load_data()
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
            print("Feature coming soon or invalid input.")
        elif main_choice == "2":
            print("Feature coming soon or invalid input.")
        elif main_choice == "2":
            print("Feature coming soon or invalid input.")
        elif main_choice == "5":
            print("Feature coming soon or invalid input.")
        elif main_choice == "7":
            print("Feature coming soon or invalid input.")
        elif main_choice == "8":
            print("Exiting and saving data...")
            # save_data()
            break
        else:
            print("Feature coming soon or invalid input.")

if __name__ == "__main__":
    main()