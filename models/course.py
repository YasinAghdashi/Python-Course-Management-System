from . import teacher as T , student as std , exeptions
"""_______________Course______________"""

class Course :
    def __init__(self , name , teacher , capacity):
        self.name = name
        self.teacher = teacher
        self.capacity = capacity
        self.__students = []
        self.teacher.add_course(self)
        
    @property 
    def name (self):
        return self.__name 
    @name.setter 
    def name (self , value):
        if not isinstance(value, str) or value.strip()=="":
            raise ValueError(" please enter a string")
        self.__name = value
    @property 
    def teacher (self):
        return self.__teacher 
    @teacher.setter 
    def teacher (self , value):
        if not isinstance(value, T.Teacher):
            raise TypeError(" please enter a teacher class")
        self.__teacher = value
    @property 
    def capacity (self):
          return self.__capacity 
    @capacity.setter 
    def capacity (self , value):
          if type(value) != int or value <= 0:
              raise TypeError(" please enter a postive number")
          self.__capacity = value
    @property 
    def students (self):
        return self.__students
    def add_student(self , student):
        if not isinstance(student, std.Student):
            raise TypeError("enter a student")
        elif  student in self.students:
                raise exeptions.DuplicateStudentError("student is in corse")
        elif len(self.students) >= self.capacity:
                raise exeptions.CourseFullError("the corse is full")
        self.students.append(student)
        student.add_course(self)
    def remove_student( self,student):
        if not student in self.students:
            raise ValueError("student is not in this corse")
        self.__students.remove(student)
        student.remove_course(self)
    def show_students(self):
        if not self.students:
            print("no students in corse")
        else:
            for i in self.students :
                print(i)
    def __str__(self):
        return f"name : {self.name} \nteacher : {self.teacher} \ncapacity : {self.capacity}"
    def __repr__(self):
        return f"course(name : {self.name} \nteacher : {self.teacher} \ncapacity : {self.capacity})"
    def __len__(self):
        return len(self.students)
    def __eq__(self , another):
        if not isinstance(another, Course):
            raise NotImplemented
        return self.name == another.name and self.teacher == another.teacher
    def __add__(self , another):
        if not isinstance(another, Course):
            raise NotImplemented
        result = Course(f"{self.name}_{another.name}", self.teacher, self.capacity + another.capacity)
        corse_students = set(self.students + another.students)
        for student in corse_students:
            result.add_student(student)
        return result
    def __getitem__(self , value):
        return self.students[value]
    def __contains__(self , value):
         if not isinstance(value, std.Student):
             return False
         return value in self.students
    def __iter__(self):
        return iter(self.students)
courses = []