import json
import os

class Functions():
    def __init__(self):
        self.DATA_FILE = "school_data.json"
        self.data = {
            "students": [],
            "teachers": [],
            "subjects": [],
            "grades": [],
            "enrollments": [],
            "scores": []
        }
        self.load_data()


        # --- Core Utility Functions ---

    def save_data(self):
        """Saves the global data dictionary to a JSON file."""
        try:
            with open(self.DATA_FILE, "w") as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_data(self):
        """Loads data from the JSON file on startup."""
        global data
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, "r") as f:
                    loaded_data = json.load(f)
                    self.data.update(loaded_data)
            except Exception as e:
                print(f"Error loading data: {e}")
    
    # --- Validation Helpers ---

    def get_alpha_input(self,prompt):
        """Ensures input contains only letters and spaces."""
        while True:
            val = input(prompt).strip()
            if val.replace(" ", "").isalpha():
                return val
            print("Invalid input! Please use letters only (no numbers or symbols).")

    def get_numeric_input(self,prompt):
        """Ensures input contains only numbers."""
        while True:
            val = input(prompt).strip()
            if val.isdigit():
                return val
            print("Invalid input! Please enter numbers only.")

    def get_non_empty(self,prompt):
        """Ensures input is not blank."""
        while True:
            val = input(prompt).strip()
            if val:
                return val
            print("This field cannot be empty.")
    
    