from . import person , course , certificate
"""_______________Student______________"""
class Student(person.Person):
    def __init__(self, name, age , student_id ):
        super().__init__(name, age)
        self.student_id = student_id
        self.__courses = []
        self.__certificates =[]
    @property 
    def student_id (self):
        return self.__student_id
    @student_id.setter 
    def student_id (self , value):
        if isinstance(value , str) == False or not value.isdigit() or not len(value)>= 4:
            raise ValueError("can't crate")
        self.__student_id = value
    @property 
    def certificates (self):
        return self.__certificates
    @property 
    def courses (self):
         return self.__courses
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
    def add_certificate( self,ctf):
        if not isinstance(ctf, certificate.Certificate) or  ctf in self.certificates:
            raise ValueError("the value is no a certificate or student had certificate ")
        self.certificates.append(ctf)
    def show_certificates(self):
        if not self.certificates:
              print("No certificates available")
        else:
               for c in self.certificates:
                     print(c)
        
    @staticmethod 
    def is_valid_student_id(stid):
            return isinstance(stid, str) and stid.isdigit() and len(stid) >= 4
        
    @classmethod 
    def from_string( cls,data):
        if isinstance(data, str):
            split = data.split(',')
            return cls(split[0], int(split[1]), split[2])
        else:
            raise TypeError(" value must be string")
            
    def __str__(self):
            return f"{self.name} , {self.age} , {self.student_id}"
    def __repr__(self):
        return f"student({self.name} , {self.age} , {self.student_id})"
students = []
