class Teacher :
    def __init__(self , name: str) -> None:
        self.__name : str = name

    def get_name (self) -> str:
        return self.__name 

    def teach(self, s: "Students") -> None:
        print(f"{self.__name} is teaching {s.get_name()}")



class Students :
    def __init__(self , name : str) -> None:
        self.__name : str = name  


    def get_name (self) -> str:
        return self.__name 

teacher = Teacher("Mr. Smith") 
student = Students("John")
teacher.teach(student)  ## Mr. Smith is teaching John
    
