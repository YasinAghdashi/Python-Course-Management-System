from . import payment , person , course
"""_______________Teacher______________"""
class Teacher(person.Person , payment.Payment):
    def __init__(self, name, age , teacher_id , specialty , salary_per_course):
        super().__init__(name, age)
        self.teacher_id = teacher_id
        self.specialty = specialty
        self.__courses = []
        self.salary_per_course = salary_per_course
    @property 
    def teacher_id  (self):
        return self.__teacher_id
    @teacher_id.setter 
    def teacher_id  (self , value):
        if not isinstance(value , str) or value.strip() == "":
            raise ValueError("can't crate")
        self.__teacher_id  = value
    @property 
    def specialty (self):
         return self.__specialty
    @specialty.setter 
    def specialty (self , value):
         if not isinstance(value , str) or value.strip() == "" :
             raise ValueError("can't crate")
         self.__specialty = value
    @property 
    def courses (self):
        return self.__courses
    @property 
    def salary_per_course (self):
        return self.__salary_per_course
    @salary_per_course.setter 
    def salary_per_course (self , value):
        if type(value) != int or  value < 15 :
            raise TypeError(" the value is not valid")
        self.__salary_per_course = value
    def add_course (self , value):
         if not isinstance(value, course.Course):
             raise TypeError("Entry value must be a course")
         elif value in self.courses:
             raise ValueError("can't add repetitive corse")
         self.courses.append(value)
    def remove_course (self , value):
         if not isinstance(value, course.Course):
             raise TypeError("Entry value must be a course")
         elif value in self.courses:
             self.courses.remove(value)
         else:
              raise ValueError("Course not found")
        
    
    def calculate_payment(self):
        return len(self.courses) * self.salary_per_course
    
    def __str__(self):
        return f"{self.name} , {self.age} , {self.teacher_id} , {self.specialty}"
teachers = []