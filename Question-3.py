class Employee:
    def add_employee(self,name,base_salary):
        self.name = name
        self.base_salary = base_salary
        
    def Salary(self):
        return self.base_salary
    
class Manager(Employee):
    bonus = 500

    def Salary(self):
        total = self.base_salary + self.bonus
        print('Manager:',self.name , 'Montly Salary:',total)
        return total
    

class Devolaper(Employee):
    project_bonus = 100

    def Salary(self):
        total = self.base_salary + self.project_bonus
        print('Developer:',self.name , 'Montly Salary:',total)
        return total
    
class Intern(Employee):
    assignment = 50

    def Salary(self):
        total = self.base_salary + self.assignment
        print('Intern:',self.name , 'Montly Salary:',total)
        return total
    

m=Manager()
m.add_employee('Aradya',50000)
m.Salary()

d=Devolaper()
d.add_employee('Daryl',40000)
d.Salary()

i=Intern()
i.add_employee('Grimes',15000)
i.Salary()


        
    
# e=Employee()
# e.add_employee('Akshai',9000)
# e.Salary()