import random
sayi=random.randint(1,100)
print(sayi)
tahmin=int(input("sayiyi tahmin edin :D :"))

while True or False:
    if tahmin>sayi:
        print("sayiyi kucultun ;)")
    elif tahmin<sayi:
        print("sayiyi buyutun ;)")
    else:
        print("dogru tebrikler <3")
        break