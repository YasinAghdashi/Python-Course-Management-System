"""_______________Certificate______________"""
    
class Certificate :
    def __init__(self , name , issure , issure_date):
        self.name = name
        self.issure = issure
        self.issure_date = issure_date
    @property 
    def name (self):
        return self.__name 
    @name.setter 
    def name (self , value):
        if not isinstance(value, str) or value.strip() == "":
            raise TypeError("plese enter a string")
        self.__name = value
    @property 
    def issuer (self):
        return self.__issure 
    @issuer.setter 
    def issuer (self , value):
        if not isinstance(value, str) or value.strip() == "":
            raise TypeError("plese enter a string")
        self.__issure = value
    @property 
    def issu_date (self):
        return self.__issure_date 
    @issu_date.setter 
    def issu_date (self , value):
        if not isinstance(value, str) or value.strip() == "":
            raise TypeError("plese enter a string")
        self.__issu_date = value
    def __str__(self):
        return f"{self.name} _ {self.issure} _ {self.issure_date}"
    def __repr__(self):
        return f"Certificate({self.name}_{self.issure}_{self.issure_date})"
    