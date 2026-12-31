print('bens calc.py(improved version)\n\n')


print('welcome to bens calc.py! need an answer? ask me anything!\n')

while True:
    num1 = int(input('enter num1\n'))
    
    result = 0

    operation = int(input('''enter operation
    1 = +
    2 = -
    3 = x
    4 = /
    '''))
    
    num2 = int(input('enter num2\n'))

    match operation:
        case 1:
            result = num1+num2
        case 2:
            result = num1-num2
        case 3:
            result = num1*num2
        case 4:
            result = num1/num2
        case _:
            result = 'jije_man.org-says-that-aint-an-option-stupid\n'

    print(result)
    print('thank you for using bens calc.py\n')
