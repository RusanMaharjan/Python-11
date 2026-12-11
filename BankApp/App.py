from Functions import createAccount, findAccountbyAccountNumber
from ErrorHandling import DepositAmountError, WithdrawAmountError, AccountNotFoundError

def bankApp():
    while True:
        print('1. Create Account')
        print('2. Deposit Amount')
        print('3. Withdraw Amount')
        print('4. User Details')
        print('5. Exit')
        
        choice = int(input('Enter your transaction choice: '))
        
        if choice == 1:
            y_n = input('Do you really want to create account? ').lower()
            if y_n == 'yes':
                print('Create Account')
                try:
                    createAccount()
                except DepositAmountError as e:
                    print(f'DepositAmountError: {e}')
                except ValueError as e:
                    print(f'ValueError: {e}')
            else:
                print('Continue with your transaction.')
                
        elif choice == 2:
            print('Deposit Amount')
            y_n = input('Do you really want to deposit amount? ').lower()
            if y_n == 'yes':
                acc_number = input('Enter your account number: ')

                try:
                    find_acc = findAccountbyAccountNumber(acc_number)

                    if find_acc:
                        amount = int(input('Enter your deposit amount: '))
                        find_acc.depositAmount(amount)
                except ValueError as e:
                    print(f'ValueError: {e}')
                except DepositAmountError as e:
                    print(f'DepositAmountError: {e}')
                except AccountNotFoundError as e:
                    print(f'AccountNotFoundError: {e}')
            else:
                print('Continue with your transaction.')
                        
        elif choice == 3:
            print('Withdraw Amount')
            y_n = input('Do you really want to withdraw amount? ').lower()
            if y_n == 'yes':
                acc_number = input('Enter your account number: ')

                try:
                    find_acc = findAccountbyAccountNumber(acc_number)

                    if find_acc:
                        amount = int(input('Enter your withdraw amount: '))
                        find_acc.withdrawAmount(amount)
                except ValueError as e:
                    print(f'ValueError: {e}')
                except WithdrawAmountError as e:
                    print(f'DepositAmountError: {e}')
                except AccountNotFoundError as e:
                    print(f'AccountNotFoundError: {e}')
            else:
                print('Continue with your transaction.')

                
        elif choice == 4:
            print('User Details')
            y_n = input('Do you really want to see user details? ').lower()
            if y_n == 'yes':
                acc_number = input('Enter your account number: ')

                try:
                    find_acc = findAccountbyAccountNumber(acc_number)

                    if find_acc:
                        find_acc.userDetails()
                except AccountNotFoundError as e:
                    print(f'AccountNotFoundError: {e}')
            else:
                print('Continue with your transaction.')
                
        elif choice == 5:
            print('Thank you for choosing us.')
            break
        else:
            print('Invalid input.')