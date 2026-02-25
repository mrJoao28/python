class User :
    count = 0
    def __init__(self,name,age,docs):
        self.name = name
        self.age = age
        self.docs = docs
        User.count+=1
    def transferencia(self,value,person):
        return f"You give ${value} to {person}"
    
    def recive(self,value,person):
        return f"You recive ${value} from {person}"
    
    def show_users(self):
        return f"The total of users is {User.count}"
        

class Employees:
    count = 0
    def __init__(self,name,age,docs,position):
        self.name = name
        self.age = age
        self.docs = docs
        self.position = position
        Employees.count+=1

    def se_demitir(self):
        return f"{self.name} se demitiu"
    
    def show_employees(self):
        return f"The total of employees is {Employees.count}"
    
    def show_employee(self):
        return f"{self.name} is {self.age} , his docs is {self.docs} , and his position is {self.position} "

    

class CEO(Employees) :
    def decision(self):
        return f"The {self.name} is in meeting"
    
    def speach(self):
        return f"The {self.name} is giving a speach"
    

class Agent(Employees):
    def talk_to_client(self,client):
        return f"The {self.name} is talking to {client}"
    
    def give_money(self,client,value):
        return f" {self.name} , you give {value} to {client}"
    
    def delete_counts(self,client):
        return f"{self.name} delete the account of {client} user"
    

    



