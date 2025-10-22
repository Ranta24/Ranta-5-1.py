PS C:\Users\Home> & C:/Users/Home/AppData/Local/Microsoft/WindowsApps/python3.12.exe c:/Users/Home/Downloads/Ranta-5.py
PS C:\Users\Home> python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> a = float(input("Введите первое число: "))
Введите первое число: 5
>>> b = float(input("Введите второе число: "))
Введите второе число: 3
>>> if a > b:
... print(f"Большее число 5, меньшее число 3")
  File "<stdin>", line 2
    print(f"Большее число 5, меньшее число 3")
    ^
IndentationError: expected an indented block after 'if' statement on line 1
>>> print(f"Большее число: 5, меньшее число: 3")     
Большее число: 5, меньшее число: 3
>>> print(f"Большее число: 3, меньшее число: 5")     
Большее число: 3, меньшее число: 5
>>> import math
>>> x = float(input("Введите значение x: "))
Введите значение x: 6
>>> y = math.sin(0.0109**2)
>>> 3 * 0,00011881
  File "<stdin>", line 1
    3 * 0,00011881
          ^^^
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
>>> print(f"Значение y: 0,4") 
Значение y: 0,4
>>> import math
>>> x = float(input("Введите значение x: "))
Введите значение x: 3
>>> y = math.sin(6)**2 
>>> y = math.sin(3)**2 
>>> y = -1 * 0,03
  File "<stdin>", line 1
    y = -1 * 0,03
               ^
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
>>> print(f"Значение y: -0,03") 
Значение y: -0,03
>>> x = float(input("Введите координату x: "))
Введите координату x: 4
>>> y = float(input("Введите координату y: "))
Введите координату y: 5
>>> print("Точка попадает в область I - 5") 
Точка попадает в область I - 5
>>> x = float(input("Введите координату x: "))
Введите координату x: 3
>>> y = float(input("Введите координату y: "))
Введите координату y: 6
>>> print("Точка попадает в область II - 6") 
Точка попадает в область II - 6
