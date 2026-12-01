#Jeremy Was here 
#Program works fine
def is_even(num):
    return num % 2 == 0

def is_odd(num):
    return num % 2 != 0

my_number = int(input('enter a number: '))

x = my_number

y = 1

while y < 100:
    if is_even(x):
        y = y + 3
        x = x + 2
    elif is_odd(x):
        y = y + x // 2
        x = x - 7
    elif x >= 0:
        print('error')

if y >= 100:
    print('y is: ' + str(y))
    print('x is: ' + str(x))
else:
    print('error')
