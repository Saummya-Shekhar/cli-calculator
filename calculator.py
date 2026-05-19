import logging
import time

storage = []

logging.basicConfig(
    level=logging.INFO, 
    filename="calculator.log",
    format="%(asctime)s - %(levelname)s - %(message)s"
    )

memory = 0
logging.info("Program Started")

def get_numbers():
    try: 
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))
        return a,b
    except ValueError:
        print("Invalid Numeric Input")
        logging.error("Invalid Numeric Input")
        return None


def add():
    numbers = get_numbers()
    if numbers is None:
        return
        
    a,b = numbers

    
    result = a+b
    print(f"{a} + {b} = {result}")
    logging.info(f"{a} + {b} = {result}")

    global memory
    memory = result
    logging.info(f"memory updated to {memory}")

    storage.append(f"{a} + {b} = {result}")


def subtract():
    numbers = get_numbers()
    if numbers is None:
        return
        
    a,b = numbers
    result = a-b
    print(f"{a} - {b} = {result}")
    logging.info(f"{a} - {b} = {result}")

    global memory
    memory = result
    logging.info(f"memory updated to {memory}")
    storage.append(f"{a} - {b} = {result}")


def multiply():
    numbers = get_numbers()
    if numbers is None:
        return
        
    a,b = numbers
    result = a*b
    print(f"{a} * {b} = {result}")
    logging.info(f"{a} * {b} = {result}")
    storage.append(f"{a} * {b} = {result}")

    global memory
    memory = result
    logging.info(f"memory updated to {memory}")
    

def divide():
    try:
        numbers = get_numbers()
        if numbers is None:
            return
        
        a,b = numbers
        
        result = a/b
        print(f"{a} / {b} = {result}")
        logging.info(f"{a} / {b} = {result}")
        global memory
        memory = result
        logging.info(f"memory updated to {memory}")
        storage.append(f"{a} / {b} = {result}")

    except ZeroDivisionError:
        print("Error: Division by 0")
        logging.error("Division by zero")

def view_memory():
    global memory
    print(f"Memory = {memory}")
    logging.info("Memory viewed")

def clear_memory():
    global memory
    memory = 0
    print("Memory cleared")
    logging.info("memory cleared")

def calculation_history():
    if len(storage) == 0:
        print("Empty history")
    else: 
        for i in storage:
            print(i)
        logging.info("Calculation History Viewed")

def exponent():
    a = int(input("Enter base: "))
    b = int(input("Enter exponent: "))
    result = a**b
    print(f"{a} ^ {b} = {result}")
    logging.info('f"{a} ^ {b} = {result}"')
def main():
    global memory
    time.sleep(1)
    print()
    print("------------------------------------------")
    print("Press 1 for addition")
    print("Press 2 for subtraction")
    print('Press 3 for multiplication')
    print("Press 4 for division")
    print('Press 5 to exit calculator')
    print("Press 6 to view memory")
    print("Press 7 to clear memory")
    print("Press 8 to view Calculation History")
    print()

    try:
        x = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid Menu Input")
        logging.error("Invalid Menu Input")
        return

    if x == 1:
        logging.info("Operation Selected: addition")
        add()

    elif x == 2:
        logging.info("Operation Selected: subtraction")
        subtract()

    elif x == 3:
        logging.info("Operation Selected: multiplication")
        multiply()

    elif x == 4:
        logging.info("Operation Selected: division")
        divide()

    elif x == 5:
        logging.info("Program exited")
        logging.info("---------------------------------")
        exit()

    elif x == 6:
        view_memory()

    elif x == 7:
        clear_memory()

    elif x == 8:
        calculation_history()

    else:
        print("Invalid choice")
        logging.warning("Invalid choice")

while True:
    main()



