# Простой калькулятор на Python
while True:
    print("=== ВЫБЕРИТЕ ТИП ОПЕРАТОРА ===")
    print("1 - Арифметические (+, -, *, /)")
    print("2 - Сравнения (==, !=, >, <)") 
    print("3 - Логические (and, or, not)")
    print("4 - Побитовые (&, |, ^)")
    print("5 - Принадлежности (in, not in)")
    print("6 - Тождественности (is, is not)")
    print("0 - Выход")
    
    SHM = input("Ваш выбор: ")
    
    if SHM == "0": 
        print("SHM TEAM - завершение работы!")
        break
    
    # 1. Арифметические операторы
    elif SHM == "1":
        SHM1 = float(input("Первое число: "))
        SHM2 = float(input("Второе число: "))
        SHM_OP = input("Оператор (+, -, *, /, //, %, **): ")
        
        if SHM_OP == "+": print(SHM1 + SHM2)
        elif SHM_OP == "-": print(SHM1 - SHM2)
        elif SHM_OP == "*": print(SHM1 * SHM2)
        elif SHM_OP == "/": print(SHM1 / SHM2)
        elif SHM_OP == "//": print(SHM1 // SHM2)
        elif SHM_OP == "%": print(SHM1 % SHM2)
        elif SHM_OP == "**": print(SHM1 ** SHM2)
        else: print("SHM TEAM: неверный оператор!")
    
    # 2. Операторы сравнения
    elif SHM == "2":
        SHM1 = float(input("Первое число: "))
        SHM2 = float(input("Второе число: "))
        SHM_OP = input("Оператор (==, !=, >, <, >=, <=): ")
        
        if SHM_OP == "==": print(SHM1 == SHM2)
        elif SHM_OP == "!=": print(SHM1 != SHM2)
        elif SHM_OP == ">": print(SHM1 > SHM2)
        elif SHM_OP == "<": print(SHM1 < SHM2)
        elif SHM_OP == ">=": print(SHM1 >= SHM2)
        elif SHM_OP == "<=": print(SHM1 <= SHM2)
        else: print("SHM TEAM: неверный оператор!")
    
    # 3. Логические операторы
    elif SHM == "3":
        SHM1 = input("Первое значение (True/False): ").lower() == "true"
        SHM_OP = input("Оператор (and, or, not): ")
        
        if SHM_OP == "not":
            print(not SHM1)
        else:
            SHM2 = input("Второе значение (True/False): ").lower() == "true"
            if SHM_OP == "and": print(SHM1 and SHM2)
            elif SHM_OP == "or": print(SHM1 or SHM2)
            else: print("SHM TEAM: неверный оператор!")
    
    # 4. Побитовые операторы
    elif SHM == "4":
        SHM1 = int(input("Первое целое число: "))
        SHM2 = int(input("Второе целое число: "))
        SHM_OP = input("Оператор (&, |, ^, <<, >>): ")
        
        if SHM_OP == "&": print(SHM1 & SHM2)
        elif SHM_OP == "|": print(SHM1 | SHM2)
        elif SHM_OP == "^": print(SHM1 ^ SHM2)
        elif SHM_OP == "<<": print(SHM1 << SHM2)
        elif SHM_OP == ">>": print(SHM1 >> SHM2)
        else: print("SHM TEAM: неверный оператор!")
    
    # 5. Операторы принадлежности
    elif SHM == "5":
        SHM_LIST = input("Элементы списка через пробел: ").split()
        SHM_ITEM = input("Искомый элемент: ")
        SHM_OP = input("Оператор (in, not in): ")
        
        if SHM_OP == "in": print(SHM_ITEM in SHM_LIST)
        elif SHM_OP == "not in": print(SHM_ITEM not in SHM_LIST)
        else: print("SHM TEAM: неверный оператор!")
    
    # 6. Операторы тождественности
    elif SHM == "6":
        SHM1 = input("Первое значение: ")
        SHM2 = input("Второе значение: ")
        SHM_OP = input("Оператор (is, is not): ")
        
        if SHM_OP == "is": print(SHM1 is SHM2)
        elif SHM_OP == "is not": print(SHM1 is not SHM2)
        else: print("SHM TEAM: неверный оператор!")
    
    else:
        print("SHM TEAM: неверный выбор меню!")