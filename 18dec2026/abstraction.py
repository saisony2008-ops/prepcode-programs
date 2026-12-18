from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self): pass
class cash(payment):
    def pay(self):
        print("cash payment")
cash().pay()            
