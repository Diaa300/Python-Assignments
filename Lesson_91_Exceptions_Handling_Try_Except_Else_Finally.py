# -------------------------------------------------
# ---Exceptions_Handling_Try_Except_Else_Finally---
# -------------------------------------------------

try:

    num1 = int(input("Enter Frist Number: "))
    num2 = int(input("Enter Second Number: "))
    result = num1/num2
    
except ZeroDivisionError:

    print("Zero Error")

except ValueError:

    print("Value Not Found")

else:
    print(result)


finally:

    print("Print Whatever Happen")