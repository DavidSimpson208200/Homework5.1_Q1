def quadraticFormula1(a,b,c):
    x1 = (-b + ((b ** 2) - (4 * a * c)) ** 0.5) / (2 * a)
    return x1
def quadraticFormula2(a,b,c):
    x2 = (-b - ((b ** 2) - (4 * a * c)) ** 0.5) / (2 * a)
    return x2

a = int(input("type in A :"))
b = int(input("type in B :"))
c = int(input("type in C :"))

print("The first root is:",quadraticFormula1(a,b,c))
print("The second root is:",quadraticFormula2(a,b,c))
