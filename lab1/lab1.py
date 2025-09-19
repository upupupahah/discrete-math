"""
U = [-30, 30]

Реализовать:
1. Задание и вывод на экран минимум трёх множеств
    1.1. Проверка корректности количества элементов, отсутствия повторяющихся элементов

2. Возможность исправления ошибок без перезапуска программы 

3. Сохранение заданных множеств после выполнения над ними операций 

4. Осуществление над множествами операций объединения, пересечения, разности, симметричной разности, дополнения
    4.1. Нормальное обозначение пустого множества 

5. Возможность добавления впоследствии функции задания и расчёта формул


Отчёт по лабе:
1. Постановка задачи

2. Краткое описание решения (структуры данных, методы итд)

3. Результаты тестирования, отражающие весь функционал

4. Либо ссылка на гитхаб, либо приложение основной рукописной части кода 

rustamkhanova@ya.ru
"""
# -------------------------------------------------------------------------------------


# библиотеки
import random
import os
from operations import unificate, intersection, difference, sym_difference, addition

# функция изменения введенных множеств
def change_sets(sets):
    if sets == None:
        print("Ошибка! Множества еще не созданы!")
        return None
    
    print("\n--- ИЗМЕНЕНИЕ СУЩЕСТВУЮЩИХ МНОЖЕСТВ ---")
    print_sets(sets, [0, 1, 2])
    a = input("Введите порядковый номер множества для изменения (1-3): ")

    print(f"\n--- МНОЖЕСТВО {a} ---")
    print("Выберите способ создания:")
    print("1 - Ручной ввод")
    print("2 - Случайная генерация")
    print("3 - Генерация с параметрами")
            
    choice = input("Выберите способ (1-3): ")
            
    mode_map = {
        "1": "manual",
        "2": "random",
        "3": "param"
        }
    
    if choice in mode_map:
        mode = mode_map[choice]
        sets[int(a)-1] = create_set(int(a)-1, mode)
    else:
        print("Неверный выбор! Попробуйте снова.")

# отладочная функция для вывода выбранных множеств
def print_sets(sets, indexes):
    if sets:
        print("\nЗадействованные множества:")
        for i in indexes:
            print(f"Множество {i+1}", sets[i])
        return
    else:
        print("Множества еще не созданы!")

# очистка консоли при возврате в меню
def clear_console():
    os.system('clear')

# создание 1 множества
def create_set(set_number, mode):
    if mode == "manual":
        print(f"\n--- РУЧНОЙ ВВОД МНОЖЕСТВА {set_number} ---")
        a = []
        k = int(input(f"Введите длину множества {set_number}: "))
        for j in range(k):
            element = int(input(f"Введите {j+1}й элемент множества {set_number}: "))
            a.append(element)
        result = sorted(set(a))
        print(f"Множество {set_number} создано: {result}")
        return result
        
    elif mode == "random":
        print(f"\n--- СЛУЧАЙНАЯ ГЕНЕРАЦИЯ МНОЖЕСТВА {set_number} ---")
        a = []
        rand_len = random.randint(2, 10)
        print(f"Длина множества {set_number}: {rand_len}")
        for l in range(rand_len):
            a.append(random.randint(-30, 30))
        result = sorted(set(a))
        print(f"Множество {set_number}: {result}")
        return result
        
    elif mode == "param":
        print(f"\n--- СОЗДАНИЕ С ПАРАМЕТРАМИ ---")

        '''
        - по знаку 
        - четность
        - кратность n
        '''
        a = []

        # ввод параметров
        math_sign = input("Введите параметр знака множества (только + или - ): ")
        parity = int(input("Введите параметр чётности (1 - только нечётные, 2 - только чётные): "))
        multiplicity = int(input("Введите значение числа, кратному которым будет множество: (0 - пропуск параметра): "))

        length = int(input(f"Введите длину множества {set_number} (из-за наличия параметров множество может оказаться меньше необходимой длины): "))

        for i in range(-30, 31):
            # проверка знака
            if math_sign == "+" and i <= 0: continue
            if math_sign == "-" and i >= 0: continue
            # проверка чётности
                # нечётные не должны быть чётными
            if parity == 1 and i % 2 == 0: continue
                # чётные не должны быть нечётными
            if parity == 2 and i % 2 != 0: continue
            # проверка кратности + если multiplicity != 0
            if multiplicity != 0 and i % multiplicity != 0: continue
            
            a.append(i)
            if len(a) >= length:
                break
        result = sorted(set(a))
        print(f"Множество {set_number}: {result}")
        return result

# создание всех множеств
def create_all_sets():
    all_tuples = []
    for i in range(1, 4):
        while True:
            print(f"\n--- МНОЖЕСТВО {i} ---")
            print("Выберите способ создания:")
            print("1 - Ручной ввод")
            print("2 - Случайная генерация")
            print("3 - Генерация с параметрами")
            
            choice = input("Выберите способ (1-3): ")
            if 3 < int(choice) < 1:
                print("Ошибка выбора!")
                return

            mode_map = {
                "1": "manual",
                "2": "random",
                "3": "param"
            }
            
            if choice in mode_map:
                mode = mode_map[choice]
                current_set = create_set(i, mode)
                if current_set is not None:
                    all_tuples.append(current_set)
                    break
                else:
                    print("Ошибка при создании множества. Попробуйте снова.")
            else:
                print("Неверный выбор! Попробуйте снова.")
    
    print(f"\nВсе множества созданы:")
    for i, s in enumerate(all_tuples, 1):
        print(f"Множество {i}: {s}")
    
    return all_tuples


def perform_operation(sets):
    """Выполняет операции над множествами"""
    if not sets:
        print("Сначала создайте множества!")
        return
    
    print("\n--- ВЫБОР ОПЕРАЦИИ ---")
    print("1 - Объединение множеств")
    print("2 - Пересечение множеств")
    print("3 - Разность множеств")
    print("4 - Симметрическая разность")
    print("5 - Дополнение")
    
    choice = input("Выберите операцию (1-5): ")
    
    if len(sets) < 3:
        print("Введено недостаточное количество множеств для выполнения операций!")
        return
    
    # объединение
    if choice == "1":
        print('\n\n~~~ Объединение ~~~')
        print_sets(sets, [0,1,2])
        
        result = unificate(sets[0], sets[1], sets[2])
        if result == []:
            print(f"Объединение всех множеств: ∅")
        else:
            print(f"Объединение всех множеств: {sorted(result)}")

    # пересечение
    elif choice == "2":
        print('\n\n~~~ Пересечение ~~~')
        print_sets(sets, [0,1,2])

        result = intersection(sets[0], sets[1], sets[2])
        if result == []:
            print("Пересечение всех множеств: ∅")
        else:
            print(f"Пересечение всех множеств: {sorted(result)}")
    
    # разность
    elif choice == "3":
        print('\n\n~~~ Разность ~~~')

        a = input("\nВыберите основное множество для разности:")
        if 3 < int(a) < 0:
            print("Ошибка! неверный выбор множества")
            return
        b = input("\nВыберите вычитаемое множество для разности:")
        if 3 < int(b) < 0:
            print("Ошибка! неверный выбор множества")
            return
        elif int(a) == int(b):
            print("Ошибка! выбрано одно и то же множество")
            return

        print_sets(sets, [int(a)-1, int(b)-1])

        set1 = sets[int(a)-1]
        set2 = sets[int(b)-1]
        result = difference(set1, set2)

        if result == []:
            print(f"\nРазность множеств {a} и {b}: ∅")
        else:
            print(f"\nРазность множеств {a} и {b}: {sorted(result)}")

    # симметрическая разность
    elif choice == "4":
        print('\n\n~~~ Симметрическая разность ~~~')

        a = input("\nВыберите первое множество для симметрической разности (1-3): ")
        if 3 < int(a) < 0:
            print("Ошибка! неверный выбор множества")
            return
        b = input("Выберите второе множество для симметрической разности (1-3): ")
        if 3 < int(b) < 0:
            print("Ошибка! неверный выбор множества")
            return
        if int(a) == int(b):
            print("Ошибка! выбрано одно и то же множество")
            return

        print_sets(sets, [int(a)-1, int(b)-1])

        set1 = sets[int(a)-1]
        set2 = sets[int(b)-1]

        result = sym_difference(set1, set2)

        if result == []:
            print(f"Симметрическая разность множеств {a} и {b}: ∅")
        else:
            print(f"Симметрическая разность множеств {a} и {b}: {sorted(result)}")

    # дополнение
    elif choice == "5":
        print('\n\n~~~ Дополнение ~~~')

        a = input("\nВыберите множество для дополнения: ")
        if 3 < int(a) < 0:
            print("Ошибка! неверный выбор множества")

        print_sets(sets, [int(a)-1])
        
        set1 = sets[int(a)-1]
        result, low, high = addition(set1)

        if result == []:
            print(f"Дополнение множества {a} до границ [{low}, {high}]: ∅")
        else:
            print(f"Дополнение множества {a} до границ [{low}, {high}]: {sorted(result)}")

    else:
        print("Неверный выбор!")

# отображение главного меню
def menu():
    print("\n" + "="*50)
    print('Лабораторная работа 1 "Операции над множествами"')
    print("="*50)
    print("ГЛАВНОЕ МЕНЮ")
    print("1 - Создание множеств")
    print("2 - Изменение множеств")
    print("3 - Просмотр текущих множеств")
    print("4 - Выбор операции")
    print("5 - Сброс прогресса")
    print("6 - Выход")
    print("="*50)

# основная функция: интерфейс и запуск остальных функций
def main():
    current_sets = None
    
    while True:
        clear_console()
        menu()
        choice = input("Выберите пункт меню (1-5): ")
        
        if choice == "1":
            clear_console()
            current_sets = create_all_sets()
        
        elif choice == "2":
            change_sets(current_sets)

        elif choice == "3":
            clear_console()
            print_sets(current_sets, [0,1,2])
        
        elif choice == "4":
            clear_console()
            perform_operation(current_sets)
        
        elif choice == "5":
            clear_console()
            current_sets = None
            print("Прогресс сброшен! Все множества удалены.")
        
        elif choice == "6":
            print("Выход из программы...")
            break
        
        else:
            print("Неверный выбор! Попробуйте снова.")
        
        # Пауза перед следующим шагом
        if choice != "5":
            input("\nНажмите Enter для возврата в главное меню...")
    
    # перезапуск
    f = True
    while f:
        restart = input("\nХотите перезапустить? (y/n): ")
        if restart.lower() == 'y':
            clear_console()
            main()
            break
        elif restart.lower() == 'n':
            print("До свидания!")
            break
        else:
            print("Повторите ввод...")

# запуск
main()