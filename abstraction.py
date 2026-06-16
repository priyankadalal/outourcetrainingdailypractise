from abc import ABC, abstractclassmethod
#blueprint

class ATM(ABC):
    @abstractclassmethod
    def withdraw(self):
        pass
    @abstractclassmethod
    def check_balance(self):
        pass

class SBI(ATM):
    def withdraw(self):
        server="SBI core bokking"
        language ="Java 8"
        database= "Oracle 08"
    print("cash withdrawl successful")

    def check_balance(self):
        server="SBI core booking server"
        language ="Java 8"
        database= "Oracle 08"
    print("Balance: 10000")

sbi=SBI()
sbi.withdraw()
sbi.check_balance()