# Step 1: Define the class
class Student:
    # Step 2: Initialize attributes
    def __init__(self, name, score):
        self.name = name
        self.score = score

    # Step 3: Create the method inside the class
    def display_info(self):
        return f"Student {self.name} scored {self.score} points."

# Step 4: Create an object (instance) and call the method
student1 = Student("Alex", 100)
print(student1.display_info())