from pyfiglet import figlet_format
from rich import print
from rich.padding import Padding

print(figlet_format('Simple Calculator',font='graffiti')) #Title

run= True #Status Running/stop

while run:
    try:
        print('''
------ Simple Calculator ------
Choose an operation:
[red]1.[/] Add
[red]2.[/] Subtract
[red]3.[/] Multiply
[red]4.[/] Divide
[black on white]5.[/] Exit
-------------------------------
''')    #Guides

        operation= int(input("Enter your choice: "))
        if operation == 5:
            print("[bold]Have a good day[/]")
            run = False #Ending the program
        elif operation<5 and operation>0:
            num1= float(input("Enter first number: ")) #Entering first number
            num2= float(input("Enter second number: ")) #Entering second number

            if operation == 1:
                result= num1 + num2
            elif operation == 2:
                result= num1 - num2
            elif operation == 3:
                result= num1 * num2
            elif operation == 4:
                if num2 == 0:
                    print("[bold red]Error:[/] Division by zero is not allowed.")
                    continue
                else:
                    result= num1 / num2

            presult= Padding(f"[red bold italic]Result: {result}[/]", (4,4)) #Print result
            print(presult)  #Printing result
        else:
            print("something is wrong, Try again")
    except Exception as Error:
        print(f"There is an Error: {Error}\n Try again")