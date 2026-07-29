class AddisBank:
    def __init__(self):
        self.registery={}
        self.transaction=[]
        self.config={"min_amount": 50}
    def show_menu(self):
      print("/n====================Addis Bank ==================ye=======")
      print("1,create an account")
      print("2, view all the accounts")
      print("3, find accounts")
      print("4, deposit")
      print("5, top accounts")
      print("6, withdraw")
      print("7, check balance")
      print("8, transfer money")
      print("9, exit")
    def create_account(self):
       name=input("wahts you're name")
       initial_balance=float(input("how much money do you want to start with"))
       if initial_balance<self.config["min_amount"]:
          print("you need atleast 50 birr")
          return
       else:
         import random
         account_number = random.randint(1000,9999)
      
       desire=input("savingsaccount or current account")
       accounts = {"name":name,
                   "find_number": account_number,
                   "acc_tyoe":desire,
                   "balance":initial_balance}

      
       self.registery[account_number]=accounts
       print("account created succesfullt! your account number is",account_number)
    def view_all_Accounts(self):
       for accounts in self.registery:
          print(self.registery[accounts])
    def find_account(self):
       find_number=int(input("you're account number?"))
       print(self.registery)
       
       if find_number  in self.registery:
          print("account found")
          print(self.registery[find_number])
       else:
          print("we cant find the account")
    def top_accounts(self):
       num=int(input("how many top accounts do you want to see?"))
       accounts=list(self.registery.values)
       accounts.sort(key=lambda account:account["balance"], reverse=True)
       for account in accounts :
          print(account)
    def deposit(self):
       deposit1=int(input("enter your account number"))
       deposit2=int(input("how much money do you want to add?"))
       if deposit1 in self.registery:
          self.registery[deposit1]["balance"]+=deposit2
          print("deposit succesfull!")
          print("you'r new balance is",self.registery[deposit1]["balance"])
          self.transaction.append({"type deposit", "account number", deposit1, "amount", deposit2})

#finally 
                  
    def withdraw(self):
       withdraw1=int(input("what is your account number"))
       withdraw2=int(input("how much money do you want to withdraw?"))
     
       if  withdraw1 in self.registery:
          self.registery[withdraw1]["balance"]+=withdraw2
          print("withdrawl succesfull!")
          print("your current amount is",self.registery[withdraw1]["balance"])
          self.transaction.append({"type withdraw", "account number", withdraw1, "amount", withdraw2})

    def transfer_money(self):
       transfer1=int(input("your account number please?"))
       if transfer1 not in self.registery:
          print("account not found")
          return
       transfer2=int(input("to what account do you want to transfer to?"))
       if transfer2 not in self.registery:
          print("account not found")
          return
       transfer3=float(input("how much money do u want to transfer"))
     
       if transfer1 in self.registery and transfer2 in self.registery:
          
         if self.registery[transfer1]["balance"]<transfer3:
             print("not enough balance")
             return
         else:
            self.registery[transfer1]["balance"]-=transfer3
            self.registery[transfer2]["balance"]+=transfer3
            print("transaction succesfull!")
            print("your current amount is",self.registery[transfer1]["balance"],self.registery[transfer2]["name"], "'s new amount is", self.registery[transfer2]["balance"])

            self.transaction.append({"type transfer", "account number", transfer1, "to",transfer2, "amount", transfer3})
    def check_balance(self):
       check_balance1=int(input("account number please"))
       if self.check_balance1 in self.registery:
          print(self.registery[check_balance1]["balance"])
       else:
          print("account not found")
    def transaction(self):
       if len(self.transaction)==0:
          
          print("their are no transactions")
       else:
          for transaction in self.transaction:
             print(transaction)

    




#ABCDEFG HAHAHAHAHAHA
#HIJKLMNOP

           #YES IT WORKED     

          
       
    def run(self):
        while True:
            self.show_menu()
            choice=input("choose an option")
            if choice == "1":
                self.create_account()
            elif choice=="2":
                self.view_all_Accounts()
            elif choice =="3":
               self.find_account()
            elif choice=="4":
               self.deposit()
            elif choice=="5":
             self.top_accounts()
            elif choice=="6":
               self.withdraw
            elif choice=="7":
               self.check_balance()
            elif choice =="8":
               self.transfer_money()
            elif choice=="9":
               print("===================thank u for using this bank======================")
               break
            else:
               print("check your input")
            continue_choice=input("do you want to continue yes or no")
            if continue_choice=="no":
               break
b1= AddisBank()
b1.run()
#  step 8 worked

#worked
