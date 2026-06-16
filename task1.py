#polymorphism
class car:
    def drive(self):
        print("car is driving")
class bike:
    def drive(self):
        print("bike is driving")
class cycle:
    def drive(self):
        print("cycle is driving")

c=car()
c.drive()

b=bike()
b.drive()

cy=cycle()
cy.drive()