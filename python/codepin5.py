'''
w pour creer ou ecraser le contenue d;un fichier
a pour apporter des modifications sans ecraser le contenue d'un fichier
'''
# pin=open("python/exercice_python/cour/pin5chiffres.txt","w")
# pin.write("")
# pin.close()
pin=open("pin5chiffres.txt","a")
i=0
while i<10:
    pin.write(f"0000{i} \n")
    i+=1
while i<100:
    pin.write(f"000{i} \n")
    i+=1
while i<1000:
    pin.write(f"00{i} \n")
    i+=1
while i<10000:
    pin.write(f"0{i} \n")
    i+=1
while i<100000:
    pin.write(f"{i} \n")
    i+=1
pin.close()

pin=open("pin5chiffres.txt","r")
ligne=pin.readline()
i=0
while i<100000:
    print(f"{ligne}\n")
    i+=1
    ligne=pin.readline()
pin.close()