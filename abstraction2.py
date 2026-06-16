from abc import ABC, abstractclassmethod

class Principle(ABC):
    @abstractclassmethod
    def wear_uniform(self):
        pass

    @abstractclassmethod
    def do_homework(self):
        pass

class student(Principle):
    def wear_uniform(self):
        print("uniform")
    def do_homework(self):
        print("dress")

s= student()
s.wear_uniform()
s.do_homework()