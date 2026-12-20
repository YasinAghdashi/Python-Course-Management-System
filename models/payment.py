"""_______________ABC, Payment______________"""
from abc import ABC , abstractmethod
class Payment(ABC):
    @abstractmethod 
    def calculate_payment():
        pass