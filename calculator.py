import sys
class StopError(Exception):
    pass

class Calculator:
    def __init__(self):
        self.history_list = []

    def math_operation(self, operation, x, y=None):
        operation = operation.strip().lower()

        if (operation == "sqrt" or operation == "** 0.5") and x < 0:
            raise StopError("Нельзя извлечь корень из отрицательного числа")
        
        if (operation == "div" or operation == "divide" or operation == "/") and y == 0:
            raise StopError("Нельзя делить на 0")
            
        if operation in ["add", "+", "sub", "subtract", "-", "mul", "multiply", "*", "div", "divide", "/", "pow", "power", "**"]:
            if y is None:
                return f"Ошибка: для операции '{operation}' нужно передать два числа (y отсутствует)"
        
        if operation == "add" or operation == "+":
            result = x+y
        elif operation == "sub" or operation == "subtract" or operation == "-":
            result = x-y
        elif operation == "mul" or operation == "multiply" or operation == "*":
            result = x*y
        elif operation == "div" or operation == "divide" or operation == "/":
            result = x/y
        elif operation == "pow" or operation == "power" or operation == "**":
            result = x**y 
        elif operation == "sqrt" or operation == "** 0.5":
            result = x**0.5 
        else:
            return f"Ошибка: ({operation}) такой операции нет"

        if operation in ["sqrt", "** 0.5"]:
            self.history(f"sqrt({x}) = {result}")
        else:
            self.history(f"{operation} {x} {y} = {result}")
    
        return result

    def history(self, itog):
        self.history_list.append(itog)

if __name__ == "__main__":
    args = sys.argv[1:]
    
    if len(args) == 0:
        print("Ошибка: не указана операция и аргументы.")
        sys.exit(1)
        
    operation = args[0].strip().lower()
    
    valid_operations = [
        "+", "add", "-", "sub", "subtract", 
        "*", "mul", "multiply", "/", "div", "divide", 
        "**", "pow", "power", "sqrt", "** 0.5", "история"
    ]
    
    if operation not in valid_operations:
        print(f"Ошибка: неизвестная операция: {operation}")
        sys.exit(1)

    calc = Calculator()

    if operation == "история":
        print(calc.history_list)
        sys.exit(0)
        
    try:
        if operation in ["sqrt", "** 0.5"]:
            if len(args) < 2:
                print("Ошибка: недостаточно аргументов для операции")
                sys.exit(1)
            
            try:
                x = float(args[1])
            except ValueError:
                print(f"Ошибка: некорректное число: {args[1]}")
                sys.exit(1)
                
            y = None
            
        else:
            if len(args) < 3:
                print("Ошибка: недостаточно аргументов")
                sys.exit(1)
                
            try:
                x = float(args[1])
            except ValueError:
                print(f"Ошибка: некорректное число: {args[1]}")
                sys.exit(1)
                
            try:
                y = float(args[2])
            except ValueError:
                print(f"Ошибка: некорректное число: {args[2]}")
                sys.exit(1)
        
        result = calc.math_operation(operation, x, y)
        print(f"Итог: {result}")
        print(calc.history_list)
        
    except StopError as e:
        print(f"Ошибка: {e}")

    

             
        
            

    
       