"""_______________Person______________"""
class Person :
    def __init__(self , name , age):
        self.name = name
        self.age = age
    @property
    def name (self):
        return self.__name
    @name.setter 
    def name (self , value):
        if isinstance(value , str) == False or value.strip() == "":
            raise ValueError("can't crate")
        self.__name = value
    @property
    def age (self):
         return self.__age
    @age.setter 
    def age (self , value):
         if type(value) != int  or value <= 0:
             raise ValueError("can't crate")
         self.__age = value
         
    def information (self):
      return f"Name: {self.name}, Age: {self.age}"