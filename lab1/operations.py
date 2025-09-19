# объединение множеств
def unificate(set1, set2, set3):
    result = set()
    for a in set1:
        result.add(a)
    
    for b in set2:
        result.add(b)
    
    for c in set3:
        result.add(c)
    
    return sorted(result)

# пересечение множеств
def intersection(set1, set2, set3):
    result = set()

    for a in set1:
        for b in set2:
            for c in set3:
                if a == b == c:
                    result.add(a)
                        
    return sorted(result)

# разность 2 множеств
def difference(set1, set2):
    result = set()

    for i in set1:
        if i not in set2:
            result.add(i)
    
    return sorted(result)

# симметрическая разность 2 множеств
def sym_difference(set1, set2):
    result = set()
    for i in set1:
        if i not in set2:
            result.add(i)
    for j in set2:
        if j not in set1:
            result.add(j)
    
    return sorted(result)

# дополнение множества
def addition(set1):
    tmp = input("Введите границы для дополнения множества через пробел (пустой возврат: дополнение до максимальных границ - [-30, 30]): ")
    if tmp == "":
        low, high = -30, 30
    else:
        parts = tmp.split(" ")
        low, high = int(parts[0]), int(parts[1])

    universum = set()
    for i in range(low, high + 1):
        universum.add(i)

    result = set()
    for num in universum:
        if num not in set1:
            result.add(num)

    return sorted(result), low, high

'''
# вариант дополнения 2 - дополнение до универсума без выбора границ пользователем

def addition():
    result = set()
    for i in range(-30, 31):
        result.add(i)
    
    return sorted(result)


'''