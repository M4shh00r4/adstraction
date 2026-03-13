from abc import ABC, abstractmethod

class Absclass(ABC):

    def print(self,x):
        print("Passed value: ", x)

    @abstractmethod
    def task(self):
        pass

class Test_class(Absclass):
    def task(self):
        print("We are inside test/concrete class task") 

class ConcreteClass(Absclass):

    def greet(self):
        print("Hello")

test_obj = Test_class()
test_obj.task()
test_obj.print(100)

con_obj = ConcreteClass()
con_obj.greet()