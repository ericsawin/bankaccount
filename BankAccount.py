class BankAccount:
    title = "Bear Stearns"

    def __init__(self, customer_name, current_balance, minumum_balance):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minumum_balance

    def deposit(self, amount):
        self.current_balance += amount

    def withdraw(self, amount):
        if self.current_balance >= self.minimum_balance:
            self.current_balance -= amount

    def print_customer_information(self):
        print(BankAccount.title)
        print(self.customer_name)
        print(self.current_balance)
        print(self.minimum_balance)

s1 = BankAccount("Michael Burry", 10000, 1)

s1.withdraw(100)
s1.print_customer_information()

s1.deposit(100)
s1.print_customer_information()

s2 = BankAccount("Jared Vennett", 8000, 1)

s2.withdraw(100)
s2.print_customer_information()

s2.deposit(100)
s2.print_customer_information()