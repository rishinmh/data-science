class Bank:
    def __init__(self):
        self.acc_no = 0
        self.bal = 0
        print(self.bal)

    def addB1ank(self):
        self.acc_no=int(input("enter the bank acc number: "))

    def deposit(self):
        amt=int(input("enter the amount to deposit: "))
        self.bal=self.bal+amt
        print("amount deposited successfully")
    
    def withdraw(self):
        amt=int(input("enter the amount to withdraw: "))
        self.bal=self.bal-amt
        print("amount withdrawn successfully")

    def transfer(self):
        print("transfer")
    def balance(self):
        print("current balance:", self.bal)

b=Bank()
ch=1

while ch!=0:
    print("1.add bank account")
    print("2. deposit")
    print("3. withdraw")
    print("4. transfer")
    print("5. balance")
    print("0. exit")
    ch=int(input("enter your choice: "))
    if ch==1:
        b.addBank()
    if ch==2:
        b.deposit()
    if ch==3:
        b.withdraw()
    if ch==4:
        b.transfer()
    if ch==5:
        b.balance()        
