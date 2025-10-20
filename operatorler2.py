import random
operatorler=["+","-","/","//","*","**"]
operator=random.sample(operatorler,3)
soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10)),operator[2],str(random.randint(1,10))
print(type(soru))
print(soru)
ayirici=""
soru=ayirici.join(soru)
print(soru)
soru=random.randint(1,10),operator[0],random.randint(1,10),operator[1],random.randint(1,10),operator[2],random.randint(1,10)


cevap=int(input("cevabı girin"))
sonuc=eval("soru")
print(sonuc)

if sonuc==cevap:
    print("dogru:):):)")
else:
    print(f"yanlış:(:( doğrusu {sonuc} olacaktı")
