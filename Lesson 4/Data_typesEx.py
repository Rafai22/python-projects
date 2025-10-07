# Creează o variabilă cu un oraș și afișează primul și ultimul caracter, plus versiunea cu litere mari și mici.
city = "Cluj"
first = "Cluj"
print(city.upper())
print(city.lower())
print(first[0])
print(first[-1])
print("")


# Creează o variabilă cu o vârstă (număr) și afișează un mesaj în care concatenezi text și număr.

age = str(21)
statement = "Ana are "
statement1 = " ani!"
print(statement + age + statement1)
print("")
# Ex2

name = "Andrei"
age = str(30)
statement = "Salut, ma cheama "
statement1 = " si am "
statement2 = " ani!"
print(statement + name + statement1 + age + statement2)

# Ex 3
name = "Andrei"
age = 30
print(f"Salut, ma cheama {name} si am {age} ani!")
print("")


# Fă un meniu cu 3 produse și prețuri, aliniate cu ljust() și rjust().
title = "meniu".upper()
print(title.center(20, "*"))
print("Coffee".ljust(15, ".") + "$5".rjust(5))
print("Pizza".ljust(15, ".") + "$9".rjust(5))
print("Cake".ljust(15, ".") + "$5".rjust(5))
print("")


# Lucrează cu un string "Python" și afișează bucăți diferite din el: primele 3 caractere, ultimele 3, partea din mijloc și primele 2.
word = "python"
print(word[0:3])
print(word[-3:])
print(word[1: 4])
print(word[0: 2])

# String start and end
word = "Python"
print(word.startswith("Py"))
print(word.endswith("on"))


# Boolean expresion

value = 25
print(5 * 5 == value)
print(6 * 5 == value)

# Ex 7
is_hot = True
if is_hot:
    print("Ia apa!")
else:
    print("Ia geaca")

# Ex 8
price = 100
best_price = int(100)
print(type(price))

media = 8.53
x = float(8.53)
print(type(media))

ex = 3 + 5j
print(type(ex))
print(ex.real)
print(ex.imag)

# Ex 10
num1 = "123"
num1_int = int(num1)
print(type(num1_int))
num2 = "3.04"
num2_float = float(num2)
print(type(num2_float))
