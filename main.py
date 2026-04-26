import os
import csv
import json
import sys

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        print(f"Error: {self.filename} not found.")
        return False

    def create_output_folder(self, folder="output"):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                self.students = list(csv.DictReader(f))
            print(f"Data loaded successfully: {len(self.students)} students")
        except Exception as e:
            print(f"Error: {e}")

    def preview(self):
        print("First 5 rows:")
        print("-" * 30)
        for s in self.students[:5]:
            sid = s.get('student_id', 'N/A')
            age = s.get('age', 'N/A')
            country = s.get('country', 'N/A')
            gpa = s.get('GPA', 'N/A')
            print(f"{sid} | {age} | {country} | GPA: {gpa}")
        print("-" * 30)

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        gpas = []
        for s in self.students:
            try:
                gpas.append(float(s['GPA']))
            except (ValueError, KeyError, TypeError):
                continue

        if not gpas:
            return

        high_performers = list(filter(lambda x: x > 3.5, gpas))

        self.result = {
            "total_students": len(gpas),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers_count": len(high_performers)
        }

    def print_results(self):
        if not self.result:
            return
        print("Analysis Results (Variant A)")
        print("------------------------------")
        for key, value in self.result.items():
            print(f"{key.replace('_', ' ').capitalize()}: {value}")
        print("------------------------------")

class ResultSaver:
    def __init__(self, data, outfile):
        self.data = data
        self.outfile = outfile

    def save_json(self):
        try:
            with open(self.outfile, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=4)
            print(f"Result saved to {self.outfile}")
        except Exception as e:
            print(f"Error: {e}")

def main():
    filename = "students.csv"
    
    fm = FileManager(filename)
    if not fm.check_file():
        sys.exit()
    
    fm.create_output_folder()

    dl = DataLoader(filename)
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    if analyser.result:
        saver = ResultSaver(analyser.result, "output/result.json")
        saver.save_json()

if __name__ == "__main__":
    main()