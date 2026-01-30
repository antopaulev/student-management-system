class Student:
    def __init__ ( self, name, usn, marks):
        self.name = name
        self.usn = usn
        self.marks = marks
        
    def get_average(self):
        average = round((sum(self.marks)) / (len(self.marks)))
        return average
    
    def find_grade(self):
        avg = self.get_average()
        if avg >= 90:
            print("Grade A")
        elif avg >= 80:
            print("Grade B")    
        elif avg >= 70:
            print("Grade C")
        elif avg >= 50:
            print("Grade P")
        else:
            print("Grade F")

    def display_details(self):
        print(f"\nName: {self.name}")
        print(f"USN: {self.usn}")
        print(f"Marks: {self.marks}")
        print(f"Average: {self.get_average()}")
        self.find_grade()
