son=int(input("Sonni kiriting: "))
if son>0:
    print("Son musbat")
elif son<0:
    print("Son manfiy")
yosh=int(input("Yoshingizni kiriting: "))
if yosh>=18:
    print("Xush kelinsiz!")
else :
    print("Yoshingiz yetarli emas")
login=int(input("Loginingizni kiriting: "))
parol=int(input("Parolingizni kiriting: "))
if login==12345 and parol==201312:
    print("Tizimga xush kelibsiz!")
else:
    print("Xato login yoki parol")