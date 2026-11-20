ch = "text"
print(ch)

def my_function(text):
    ch = "function text"
    print(ch)
    print(f"Inside function: {text}")

my_function("Hello, World!")
x = 3
if x == 5:
    print("x is equal to 5")
else:
    print("x is not equal to 5")
    
    
if ch.startswith("t"):
    print("ch starts with 't'")
    
class Person:
    # constructor
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}")
        
person1 = Person("Alice")
person1.greet()

class Student(Person):
    def __init__(self, name, lvl):
        super().__init__(name)
        self.level = lvl
        
    def __str__(self) -> str:
        return f"Student(name={self.name}, level={self.level})"

    def greet(self):
        print(f"Hello, my name is {self.name} and I am in level {self.level}")