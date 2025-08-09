#1
for toq in range(1,21,2):
    print(toq)
#2
a = 0
for i in range(5):
    b = int(input(f"{i+1}-sonni kiriting:"))
    a+= b
print("Yig'indisi:",a)
#3
a = input("Matn kiriting: ")
unlilar = "a e i o u A E I O U"
for b in a:
    if b in unlilar:
        print(b,"Siz kiritgan harflar unli")
#4
a = int(input("Son kiriting: "))
b = 1
for i in range(1, a+1):
    b *= i
print("Faktorial:",b)
#5
a = int(input("Sonni kiriting:"))
for son in a:
    if son > 0:
        print(son)