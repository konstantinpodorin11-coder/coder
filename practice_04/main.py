#Вариант 21

# 1. Область видимости

x = 31 #снаружи функции - внешняя переменная

def show():
    x = 21 #внутри функции - локальная переменная
    print(x)

show()
print(x)


# 2. Args

def total(*args):
    return sum(args)

print(total(21, 22, 23))


# 3. Kwargs

def person(**kwargs):
    return kwargs["name"], kwargs["age"]

print(person(name="Вадим", age=17))


# 4. Функция как параметр

def increase(x):
    return x + 1

def apply(func, x):
    return func(x)

print(apply(increase, 2))


# 5. Рекурсия

def countdown(n):
    if n <= 0:
        return

    print(n)
    countdown(n - 1)

countdown(2)
