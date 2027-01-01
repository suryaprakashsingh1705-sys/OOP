###### ----------------------------------------------------------------######

class Animal :
    def eat(self):
        print("I am eating")

    def sleep(self):
        print("I am sleeping")

class Dog(Animal):
    def bark(self):
        print("I am barking")

dog = Dog()
dog.bark()
dog.eat()
dog.sleep()


animal = Animal() 
animal.eat()    
animal.sleep()  ## only eat and sleep methods are available for animal object 



# method -- 2 
class Animal :

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def eat(self):
        print("I am eating")

    def sleep(self):
        print("I am sleeping")

class Dog(Animal):
    def bark(self):
        print("I am barking")

    def display(self):
        print(f"My name is {self.name} and I am {self.age} years old.") 

dog = Dog("Buddy", 3)
dog.bark()
dog.eat()
dog.sleep()
dog.display()  ## My name is Buddy and I am 3 years old. 




# method -- 2 
class Animal :

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def eat(self):
        print("I am eating")

    def sleep(self):
        print("I am sleeping")

class Dog(Animal): 
    def __init__(self , name: str , age : int , breed : str):  
        super().__init__(name, age)  ## calling parent class constructor
        self.breed = breed

        print("This is dog init") 

    def bark(self):
        print("I am barking")

    def display(self):
        print(f"My name is {self.name} and I am {self.age} years old.") 

dog = Dog("Buddy", 3  , "Indie") 

dog.display()  ## My name is Buddy and I am 3 years old. 




# polmorphism ... 
