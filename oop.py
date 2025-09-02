# ABSTRACT
from abc import abstractmethod, ABC

# abstract tidak bisa dibuat instance
# supaya ketika membuat sebuah factory yg  mengacu pada sebuah payment method maka dia harus mengimplementasikan hala yg sama yaitu "pay"

class PaymentProcessor(ABC):
    @abstractmethod
    def pay(amount):
        # business logic
        pass

class CashPayment(PaymentProcessor):
    def pay(setf, amount):
        print (f" You ive paid USD {amount} with Transfer")

class CreditCardPayment(PaymentProcessor) :
    def pay(setf, amount) :
        print(f"You've paid USD {amount} with Credit Card")

# payment_processor = CashPayment()
payment_processor = CreditCardPayment()
payment_processor.pay (1000)

#INSTANCE -> biasnya digunakan ketika kita punya sebuah class lain yg kita inject
class Logger:
    @staticmethod
    def info (message: str) :
        print (message)

# logger = Logger() # ngga perlu create instance manggilnya 
# logger.info()

logger = Logger.info() # -> cara yg bener