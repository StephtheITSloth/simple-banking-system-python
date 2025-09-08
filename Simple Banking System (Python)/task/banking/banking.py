# Write your code here
# In our banking system, the IIN must be 400000.
# card number should be 16-digit length.
import random

class Card:
    def __init__(self):
        self.customer_acc = None
        self.pin = None
        self.balance = 0

    def __repr__(self):
        print(f'{self.customer_acc} - {self.pin} - ${self.balance}')

    def __str__(self):
        print(f'{self.customer_acc} - {self.pin} - ${self.balance}')

    def create_account(self):
        self.customer_acc, self.pin = self.generate_acc_number()
        message = f'''Your card has been created
Your card number:
{self.customer_acc}
Your card PIN:
{self.pin}'''
        print(message)

    def log_into_account(self):
        # input user credentials
        print("Enter your card number:")
        card_number = input()
        print("Enter your PIN:")
        card_pin = input()
        verification = self.check_credentials(card_number, card_pin)
        return verification

    def generate_acc_number(self):
        issuer_id = "400000"
        pin = ""
        for n in range(10):
            issuer_id += str(random.randint(0,9))

        for n in range(4):
            pin += str(random.randint(0,9))

        return [issuer_id, pin]

    def check_credentials(self, card_number, card_pin):
        verification = False
        if card_number == self.customer_acc and card_pin == self.pin:
            verification = True
        return verification
        pass

    def acc_balance(self):
        return self.balance
        pass


def bank_menu():
    print("1.Create an account\n2. Log into account\n3. Exit")
    user_input = int(input())
    return user_input

def user_menu():
    print("1. Balance\n2. Log out\n0. Exit")
    logged_user_input = int(input())
    return logged_user_input

def main():
    user = []
    while True:
        user_input = bank_menu()
        if user_input == 1:
            new_card = Card()
            user.append(new_card)
            new_card.create_account()
        elif user_input == 2:
            verification = user[0].log_into_account()
            if verification:
                # user can now access balance
                print("You have successfully logged in!")
                logged_user_input = user_menu()
                if logged_user_input == 1:
                    balance = user[0].check_balance()
                elif logged_user_input == 2:
                    break
                elif logged_user_input == 0:
                    break
            else:
                print("Wrong card number or PIN!")

        elif user_input == 0:
            break
    print("Bye")


if __name__ == "__main__":
    main()
    pass