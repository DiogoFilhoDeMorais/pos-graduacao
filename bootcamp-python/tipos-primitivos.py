a = 15
b = True
c = 3.4
d = 'ABC'

print(type(a), type(a) == int)
print(type(b), type(b) == bool)
print(type(c), type(c) == float)
print(type(d), type(d) == str)

# Operações com tipos
print(a + 2)
print(c * 3)
print(d + ' DEF')
print(b + 5) # True é tratado como 1 em operações aritméticas
print(c // 2) # Divisão inteira
print(a % 2)  # Resto da divisão
print(a ** 2)

# Operações lógicas
b = False
print(type(True))
print(b and False)
print(b and True)
print(a and b)
print(not b)
print(b or True)