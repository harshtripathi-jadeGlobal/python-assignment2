class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.__age = age
        self.grade = grade

    def info(self):
        print("Name:", self.name)
        print("Age:", self.__age)
        print("Grade:", self.grade)
    # getter and setter for age attribute this shows encapulation
    # getter
    def get_age(self):
        return self.__age

    # setter
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")    

# highschoolstudent inherits from stundent class and adds an additional attribute grade_level and also overrides the info method to include the grade level information
class HighSchoolStudent(Student):
    def __init__(self, name, age, grade, grade_level):
        super().__init__(name, age, grade)
        self.grade_level = grade_level
    #  method overriding overriding the info mehtod from the parent class
    def info(self): 
        super().info()
        print("Grade Level:", self.grade_level)
    
    #  polymorphism
    def print_student_info(self):
       def display_info(self):
            self.info()


# creating a test function
def test_student():
    student1 = Student("Alice", 20, "A")
    student1.info()
    print("Age using getter:", student1.get_age())
    student1.set_age(21)
    print("Updated Age using getter:", student1.get_age())

    highschool_student = HighSchoolStudent("Bob", 17, "B", "11th Grade")
    highschool_student.info()
    highschool_student.print_student_info()

test_student()

