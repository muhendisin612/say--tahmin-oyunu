import random
aranan_sayi=random.randint(1,100)
deneme=0
can=int(input("can sayısını giriniz"))
while can>0: 
 tahmin_e=int(input("tahmin ettiğiniz sayıyı giriniz:"))
 can-=1
 deneme+=1

 if tahmin_e<aranan_sayi:
  print(f"{can}  can hakkınız kaldı,daha büyük bir sayı deneyiniz:")
 elif tahmin_e>aranan_sayi:
  print(f"{can} can hakkınız kaldı,daha küçük bir sayı deneyiniz:")
 else:
  print(f"Tebrikler doğru sayıyı{deneme}.denemede buldunuz.")
  print(f"Kalan can sayısı:{can}")
  break
if(can==0):
   print("can hakkınız bitti :( ")
   print("Aranan sayı:",aranan_sayi)
   