from function import add, sub, mul, div

def calculator():
    x = int(input('Enter first number: '))
    y = int(input('Enter second number: '))

    print(add(x, y))    
    print(sub(x, y))
    print(mul(x, y))
    print(div(x, y))