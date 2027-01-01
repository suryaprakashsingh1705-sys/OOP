class Student:
    # Attributes / Properties 
    name = ""
    age = 0
    gender = ""

s1 = Student()
print(s1)
# print(s1.name) 
# print(s1.age)
# print(s1.gender)  

# 2 methods 
s1 = Student()  ## students 1 
s1.name = "John"
s1.age = 20
s1.gender = "Male"
print(s1)
print(s1.name) 
print(s1.age)
print(s1.gender)    

s2 = Student()  ## students 2  / object 2
s2.name = "Jane"
s2.age = 22
s2.gender = "Female"
print(s2)
print(s2.name) 
print(s2.age)
print(s2.gender)  

# 3  methods --- 
class Student:
    # Attributes / Properties 
    name = ""
    age = 0
    gender = ""

    # methids / functions
    def display(self):
        print('This is A display function ')
        print('Name:', self.name)
        print('Age:', self.age)
        print('Gender:', self.gender) 
s1 = Student()  
s1.display()     ## print('This is A display function ') print here ...
print(s1.name) 
print(s1.age)
print(s1.gender)   

# 4  methods --- 
class Student:
    # Attributes / Properties 
    name = "" 
    age = 0
    gender = "" 

    def display(self):
        print('This is A display function ')
        print('Name:', self.name)
        print('Age:', self.age)
        print('Gender:', self.gender) 

s1 = Student()   
s1.name = "John"
s1.age = 20
s1.gender = "Male" 
s1.display()    



# 5  methods --- 
class Student:
    # Attributes / Properties 
    name = "" 
    age = 0
    gender = "" 

    def set_info(self ):
        self.name = input('Enter Name: ')
        self.age = int(input('Enter Age: '))
        self.gender = input('Enter Gender: ') 

    def display(self):
        print('This is A display function ')
        print('Name:', self.name)
        print('Age:', self.age)
        print('Gender:', self.gender) 

s1 = Student()   
s1.set_info()
s1.display()   


# 6  methods --- 
class Student:
    # Attributes / Properties 
    name = "" 
    age = 0
    gender = "" 

    def set_info(self , n: str, a: int, g: str):
        self.name = n
        self.age = a
        self.gender = g

    def display(self) -> None:
       print(f"My name is {self.name} and I am {self.age} years old and I am a {self.gender}.")

    def get_info(self) -> str:
        return self.age 

    
s1 = Student()   
s1.set_info("John", 20, "Male")
s1.display()    
print(s1.get_info())
 

s2 = Student()
s2.set_info("Jane", 22, "Female") 
s2.display()





# Attributes : 
# movie_name =  name of the movie
# total_seats  =  total number of seats in the available  
# ticket_price = price of the ticket / per 
# booking_seats = number of seats booked  / starting from 0 
# 
#  methods : 


class Movie: 
    def __init__(self, movie_name: str, total_seats: int, ticket_price: float): 
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.ticket_price = ticket_price
        self.booking_seats = 0 

    def book_seats(self, num_of_seats: int) -> None:
        if num_of_seats  > self.total_seats - self.book_seats : 
            print("Sorry, not enough seats available.")
            return
        else : 
            self.booking_seats += num_of_seats
            self.total_seats -= num_of_seats 
            print(f"Your ticket is Booked")
            print(f"Total Seats: { self.ticket_price * num_of_seats }")

    def show_status(self):
        print(f"Movie Name: {self.movie_name}")
        print(f"Total Seats: {self.total_seats}")
        print(f"Booked Seats: {self.booking_seats}")
        
    
movie1 = Movie("Avengers", 100, 10.0)
movie1.show_status() 

movie1.book_seats(5)
movie1.show_status() 

