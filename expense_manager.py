from datetime import date, timedelta, datetime
import os, csv, time, termcolor, sys
from random import choice

today = date.today()

if not os.path.exists('expenses.csv'):
    with open('expenses.csv', 'w', newline='') as f:
        csv.writer(f).writerow(["Date", "Category", "Price"])


def refresh(text=''):
    for letter in text:
        sys.stdout.write(letter)
        sys.stdout.flush()
        time.sleep(0.05)
    print("\nThis page will refresh in 5 seconds.")
    for i in range(5, 0, -1):
        print(termcolor.colored(f'\r{i}', 'red'), end='')
        time.sleep(1)
    os.system('cls')


def file_loop():
    """
    Reads the expenses CSV file line by line.

    Yields:
        list: A list containing [date, category, price] for each expense.
    """
    with open('expenses.csv', 'r') as f:
        ex = f.readlines()
        for i in ex:
            yield i.split(',')


def dec_expense(func_to_decorate):
    """
    Decorator that prints the first expense as a header
    before executing the decorated function.
    """
    def wrapper(*args, **kwargs):
        for i in file_loop():
            print(f'{i[0]:<20} {i[1]:<20} {i[2]}')
            break
        print('-' * 60)
        func_to_decorate(*args, **kwargs)
    return wrapper


def ask_continue():
    """
    Asks the user to enter yes or no for stop or continue the program.

    return: True or False based on user input.
    """
    while True:
        ask = input("Do you want to add more expenses? (y/n)").strip().lower()

        if ask in ('y', 'yes', 'yeah'):
            return True

        elif ask in ('n', 'no', 'nope'):
            return False

        else:
            print('Please enter y or n.')


def add_expense():
    """
    Adds one or more expenses to the CSV file.

    Asks the user for:
    - date (default: today)
    - category
    - amount

    Keeps asking until the user chooses to stop.
    """
    while True:
        with open('expenses.csv', 'a', newline='') as expense:

            time_added = input("Enter the time added to the expense -> yyyy-mm-dd"
                               "\ndefault is today if you just enter: ")
            if not time_added:
                time_added = today

            else:
                if not ((time_added[:2] and time_added[3:5] and time_added[6:10]).isdigit()) and ((time_added[2] and time_added[5]) == '-'):
                    print("Invalid input")
                    continue

            category = input("Enter the category of the expense: ")
            if (category.isspace()) or (not category):
                print("Invalid category.")
                continue

            try:
                amount = int(input("Enter the amount you want to add: "))
                if amount < 0:
                    print("Invalid amount.")
                    continue

            except ValueError:
                print("Please enter a number: ")
                continue

            csv.writer(expense).writerow([time_added, category, amount])

        if not ask_continue():
            break

@dec_expense
def show_all_expenses():
    """
    Shows all expenses in the CSV file.
    """
    for expense in file_loop():
        if expense[0] == 'Date':
            continue
        print(f'{expense[0]:<20} {expense[1]:<20} {expense[2]}')


@dec_expense
def show_expenses_today():
    """
    Shows today's expenses in the CSV file.
    """
    for expense in file_loop():
        if (expense[0]) == str(today):
            print(f'{expense[0]:<20} {expense[1]:<20} {expense[2]}')


def sum_expenses():
    """
    Calculates and prints the sum of all expenses.
    """
    sum_ex = 0
    for i in file_loop():
        if i[0] == 'Date':
            continue
        sum_ex += int(i[2])

    print('Sum of expenses:', sum_ex)


def show_max_expenses():
    """
    Shows the maximum expense in the CSV file from the last days that user entered.
    """
    day = int(input('Enter how many days you would like to see the max expense for: '))
    one_month_ago = today - timedelta(days=day)
    with open('expenses.csv', 'r') as f:
        max_expense = int(f.readlines()[1].strip().split(',')[2])

        for i in file_loop():
            if i[0] == 'Date':
                continue
            dt = datetime.strptime(i[0], "%Y-%m-%d").date()
            if (dt >= one_month_ago) and (dt <= today):
                expense = int(i[2])
                if expense > max_expense:
                    max_expense = expense
    print('Max expenses from one month ago:', max_expense)


def show_min_expenses():
    """
    Shows the maximum expense in the CSV file from the last days that user entered.
    """
    day = int(input('Enter how many days you would like to see the min expense for: '))
    one_month_ago = today - timedelta(days=day)
    with open('expenses.csv', 'r') as f:
        min_expense = int(f.readlines()[1].strip().split(',')[2])

        for i in file_loop():
            if i[0] == 'Date':
                continue
            dt = datetime.strptime(i[0], "%Y-%m-%d").date()
            if (dt >= one_month_ago) and (dt <= today):
                expense = int(i[2])
                if expense < min_expense:
                    min_expense = expense
        print('Min expenses from one month ago:', min_expense)



def start_menu():
    """
    Displays the main menu and handles user interaction.
    """
    menu = {1: add_expense,
            2: show_all_expenses,
            3: show_expenses_today,
            4: sum_expenses,
            5 : show_min_expenses,
            6: show_max_expenses,
            }
    while True:
        try:
            choice_menu = int(input("What would you like to do?"
                               f"\n{termcolor.colored('1)add expenses', "blue")}"
                               f"\n{termcolor.colored('2)show all expenses', 'blue')}"
                               f"\n{termcolor.colored("3)show today's expenses", 'blue')}"
                               f"\n{termcolor.colored('4)show total expenses', 'blue')}"
                               f"\n{termcolor.colored('5)show min expense', 'blue')}"
                               f"\n{termcolor.colored('6)show max expenses', 'blue')}"
                               # f"\n{termcolor.colored('7)Setting', 'blue')}"
                               "\nEnter here:"))
        except ValueError:
            print("Please enter a number.")
            refresh()
            continue

        if (choice_menu < 1) or (choice_menu > len(menu)):
            print(f"Please enter a number between 1 and {len(menu)}")
            refresh()
            continue

        menu[choice_menu]()


start_menu()