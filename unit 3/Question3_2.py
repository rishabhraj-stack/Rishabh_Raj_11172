# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name, self.department = emp_id, name, department
        self.base_salary = float(base_salary)
    def calculate_salary(self): return self.base_salary
    def display_info(self): return f"{self.emp_id} | {self.name} | {self.department}"
class FullTimeEmployee(Employee):
    def __init__(self, *args, hra=0, da=0, bonus=0): super().__init__(*args); self.hra, self.da, self.bonus = hra, da, bonus
    def calculate_salary(self): return self.base_salary + self.hra + self.da + self.bonus
class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate=0, hours_worked=0): super().__init__(*args); self.hourly_rate, self.hours_worked = hourly_rate, hours_worked
    def calculate_salary(self): return self.hourly_rate * self.hours_worked
class Intern(Employee):
    def __init__(self, *args, stipend=0, attendance_factor=1): super().__init__(*args); self.stipend, self.attendance_factor = stipend, attendance_factor
    def calculate_salary(self): return self.stipend * self.attendance_factor
def main():
    staff = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, hra=6000, da=3000, bonus=2000),
        PartTimeEmployee("E102", "Diya", "Library", 0, hourly_rate=250, hours_worked=60),
        Intern("E103", "Kabir", "Research", 0, stipend=10000, attendance_factor=0.9),
    ]
    print("MONTHLY PAYROLL REPORT")
    total = 0
    for person in staff:
        salary = person.calculate_salary(); total += salary
        print(f"{person.display_info()} | Salary: Rs. {salary:,.2f}")
    print(f"Total monthly expenditure: Rs. {total:,.2f}")
if __name__ == "__main__": main()
