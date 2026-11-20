

def my_decorator(adc):
 
    def wrapper():

        print("before function execution")

        adc()

        print("after function execution")

    return wrapper

@my_decorator

def welcome():

    print("welcome to python")

welcome()
 