
class Laptop:
    ram_options = {
        4: 0,
        8: 50,
        16: 100,
        32: 200
    }
    ssd_options = {
        256: 0,
        512: 30,
        1024: 100
    }

    def __init__(self, brand, base_price):
        self.brand = brand
        self.base_price = base_price
        self._ram = 4  
        self._ssd = 256  

    @property
    def ram(self):
        return self._ram

    @ram.setter
    def ram(self, new_ram):
        if new_ram in self.ram_options:
            self._ram = new_ram

    @property
    def ssd(self):
        return self._ssd

    @ssd.setter
    def ssd(self, new_ssd):
        if new_ssd in self.ssd_options:
            self._ssd = new_ssd

    def calculate_price(self):
        ram_price = self.ram_options[self._ram]
        ssd_price = self.ssd_options[self._ssd]
        total_price = self.base_price + ram_price + ssd_price
        return total_price

    def __str__(self):
        return f"{self.brand} Laptop with {self._ram} GB RAM and {self._ssd} GB SSD priced at £{self.calculate_price()}"

def test_laptop():
    laptop = Laptop("Dell", 999.99)
    print(f"Laptop's brand is {laptop.brand}")
    print(f"Laptop's RAM is {laptop.ram} GB")
    print(f"Laptop's ssd is {laptop.ssd} GB")
    print(f"Laptop's price is £{laptop.calculate_price()}")

    laptop.ram = 99  # 'Laptop' has no attribute 'ram'
    print(f"Laptop's RAM is {laptop.ram} GB")

    print(f"Laptop's price is £{laptop.calculate_price()}") # 999.99

    print(laptop)
    

class BankAccount:
    def __init__(self, initialAmount, acctName):
        self.balance = initialAmount
        self.name = acctName
        print(f'\nAccount "{self.name}" created.\nBalance = ${self.balance:.2f}')
    
    def getBalance(self):
        print(f'\nAccount "{self.name}" Balance = ${self.balance:.2f}')
    
    def deposit(self, amount):
        self.balance += amount
        print(f'Deposit complete \nAccount "{self.name}" Balance = ${self.balance:.2f}')
    
    def viabletransaction(self, amount):
        return self.balance >= amount
    
    def withdraw(self, amount):
        if self.viabletransaction(amount):
            self.balance -= amount
            print(f'Withdraw complete \nAccount "{self.name}" Balance = ${self.balance:.2f}')
        else:
            print(f"Insufficient funds! Withdrawal of ${amount:.2f} cannot be completed.")
     
        

            
    
    

def display_menu():
    print("\n Bank Account Menu")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

def main():
    acctName = input("Enter account name: ")
    initialAmount = float(input("Enter initial deposit amount: "))
    account = BankAccount(initialAmount, acctName)
    
    while True:
        display_menu()
        choice = input("\nChoose an option: ")
        
        if choice == '1':
            account.getBalance()
        elif choice == '2':
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)
        elif choice == '3':
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please choose a valid option.")

        input("\nPress Enter to return to the menu...") # removes menu

main()



