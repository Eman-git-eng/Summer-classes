class Employee:
    #A class method takes in the class instead of self/the instance
    #Class variables are variables that are shared across all instances
    #Inheritance allows you to inherit methods and attributes from a parent class

    raise_amt = 1.04
    num_employees = 0

    def __init__(self,first,last,pay):
        #The init function runs automatically when an object is created
        #By calling self you ensure every object is isolated so it knows where to apply the change of data 
        self.first = first 
        self.last = last 
        self.pay = pay
        Employee.num_employees += 1
        self.email = self.first + '.' + self.last + '@company.com'
        #The self.whatever are known as attributes or were data is stored


    #Method allows you to perfrom actions 
    def fullname(self):
        return '{} {}'.format(self.first, self.last)
    #When calling methods you always need brackets
    #THe instance always gets passed into functions that is why it is important to have it as an input argument for methods
    
    def apply_raise(self):
        self.pay  = int(self.pay * self.raise_amt)
        #To access class variables you can use the instance or the class name so for example Employee.raise_amount

    #A class method takes in the class instead of self/the instance
    @classmethod 
    def set_raise_amt(cls,amount):
        cls.raise_amt = amount
    @classmethod 
    def from_string(cls,emp_str):
        first, last , pay  = emp_str.split("-")
        return cls(first, last, pay)
        #By using a class method you are able to create an instance of the class

    #Static methods are methods which do not take in the instance or class they are just regular funcitions which are related to the class
    @staticmethod
    def is_workday(day):
        if day.weekday() >=5:
            return False
        return True
    

#By placing the class in the parenthesis you are able to inherit from that class
class Developer(Employee):
    raise_amt = 1.10
    #The code below allows you to override the parent classes init method and obtain more input arguments
    def __init__(self,first,last,pay,prog_lang):
        #By using super() you allow the parent class to handle the first three agruments 
        super().__init__(first,last,pay)
        self.prog_lang = prog_lang 
class Manager(Employee):
    def __init__(self,first,last,pay,employees=None):
        super().__init__(first,last,pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    
    def add_emp(self,emp):
        if emp not in self.employees:
            self.employees.append(emp)
    def remove_emp(self,emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print(emp.fullname())

           

dev_1 = Developer('John','Doe',50000, "Python")
dev_2 = Developer('Jane','Smith',60000, "Java")

mgr_1 = Manager('Sue','Smith',90000,[dev_1])
print(mgr_1.print_emps())

#Allows you to check you current instance is an instance of a class
#isinstance()
#Allows you to check if a class has a parent class
#issubclass()














