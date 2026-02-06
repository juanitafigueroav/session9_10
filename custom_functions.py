def greet():
    """
    Prints a basic greeting
    :return: None
    """
print("Hello, what a lovely day!")
print("I love walking in the park")

def average(a, b):
    """
    Prints a basic greeting to a certain person
    :param name: the name of the person to greet
    :return: None
    """
    print(f"The average of {a} and {b} is {(a+b)/2}")

def average_multiple(a,b,c):
    """
    Calculates the average of 2 or 2 numbers
    :param a:
    :param b:
    :param c:
    :return: the average of 2 or 3 numbers
    """
    if c==0:
        return(a+b)/2
    else:
        return(a+b+c)/3


def greet_name(name):
    """
       Prints a basic greeting to a certain person
       :param name: the name of the person to greet
       :return: None
       """
    print(f"Hello {name}, nice to meet you!")

#to see something, we need to "call" the function
for i in range(10):
    greet()

greet_name("Bob")
greet_name("Jessica")
average()

