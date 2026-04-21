def check_val(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print('Please enter a number.')


def get_op():
    while True:
        op = input('+, -, *, /: ')
        if op in ['+', '-', '*', '/']:
            return op
        else:
            print('Please choose a valid operation.')


def calc():
    num1 = check_val('Enter a value: ')
    act = get_op()
    num2 = check_val('Enter the second value: ')

    if act == '/' and num2 == 0:
        print('Cannot divide by zero.')
        return
    if act == '+':
        result = num1 + num2
    elif act == '-':
        result = num1 - num2
    elif act == '*':
        result = num1 * num2
    elif act == '/':
        result = num1 / num2
    print(f'The result is {result}.')


while True:
    print('i will help you with your math :)')
    calc()
    ans = input('Do you want to continue? (y/n): ').lower()
    if ans == 'y':
        continue
    elif ans == 'n':
        print('Thank you for using this program.')
        break
    else:
        print('Please choose a valid answer.')
