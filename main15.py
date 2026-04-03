import random
fname=['Anvay', 'Ishan', 'Aadit']
lname=['Upadhyay', 'Singh', 'Singh']

class name:
    def __init__(self,num=1):
        self.num=num
    def fn(self):
        for i in range(self.num):
            first=random.choice(fname)
            print(first)


    def __init__(self,num=1):
        self.num=num
    def ln(self):
        for i in range(self.num):
            last=random.choice(lname)
            print(last)
    def fln(self):
        for i in range(self.num):
            first=random.choice(fname)
            last=random.choice(lname)
            print(f'{first} {last}')
num=int(input("Enter the number of profiles you would like to create: "))
ob=name(num)
print("Random first name;",ob.fn())
print("Random last name;",ob.ln())
print("Random full name;",ob.fln())