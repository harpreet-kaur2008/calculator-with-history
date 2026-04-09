HISTORY_FILE = "history.txt"

def show_history():                     # showing the history
    file = open(HISTORY_FILE, 'r')
    lines = file.readlines()
    if len(lines) == 0:
        print("No History found")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()

def clear_history():                     #clearing the history
    file = open(HISTORY_FILE, 'w')
    file.close()
    print("History cleared.")

def save_to_history(equation, result):                   # saving the answers in history
    file = open(HISTORY_FILE, 'a')
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculate(user_input):                                  # calculation part
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. \n   Use format: number operator number(e.g 8+8)")
        return

    num1 = float(parts[0])
    op = parts[1]                                        #while writing the equstions in terminal or output panel please give spaces b/w all three parts of the equation
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "**":
        result == num1 ** num2
    elif op == "/":
        if num2 == 0:
            print("Can not divide by zero")
            return
        result = num1 / num2                      # this one is not a part of previous line that was if statement in elif condition but rather the part of elif condition
    else: 
        print("Invalid operator. \n Use only + - * / or **")
        return
     
    if int(result) == result:           # what we are doing is agr result 4.0 aata hai toh usse int that is  4 me convert krde and if float me hi answer then let it be
        result = int(result)
    print("Result:", result)
    save_to_history(user_input, result)

def main():
    print("------SIMPLE CALCULATOR (type history, clear or exit)------")
    while True:
        user_input = input("Enter calculation(+ - * /  ** ) or command (history, clear or exit)")

        if user_input == "exit":
            print("GOODBYE!!!!!")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)

main()
