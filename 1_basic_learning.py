import math

print("Hello World")
print("\n")
print("====================")
print("Variabel:")
my_name = "Codecademy"
print("Hello " + my_name + "!")
print("\n")
print("====================")
print("Input:")
name = input('what is your name?\n')
print('Hi, %s. ' % name)
print("\n")

print("====================")
print("Cek dir math:")
print(dir(math))
print("\n")

print("====================")
print("Cek help math.pow:")
print(help(math.pow))
print("\n")

print("====================")
print("Cek pow:")
print(math.pow(2, 3))
print("\n")

print("====================")
print("Cek umur:")
umur = 20
if umur >= 18:
    print("Dewasa")
else:
    print("Anak-anak")
print("\n")
print("====================")
print("For loop:")
for i in range(10):
    print(i)
print("\n")

print("====================")
print("While loop:")
x = 0
while x < 10:
    print(x)
    x += 1  
print("\n")


print("====================")
print("Luas persegi panjang:")
def hitung_luas(p,l):
    return p * l
print(hitung_luas(10, 20))
print("\n")