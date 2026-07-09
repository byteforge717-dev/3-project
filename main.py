class Avto:
    def __init__(self,model,rang,narxi,kilometr=0):
        self.model =model
        self.rang =rang
        self.narxi =narxi
        self.kilometr =kilometr
    def get_info(self):
        return(f"Model:{self.model}\n"
               f"Rang:{self.rang}\n"
               f"Narxi:{self.narxi}\n"
               f"Kilometr:{self.kilometr}")
    def update_km(self, km):
        if km >=0:
            self.kilometr+=km
        else:
            print("Kilometr manfiy mumkin emas")

avto1 = Avto("Cobalt", "Oq", "Avtomat", 15000)

# 2. Ma'lumotni chiqarish
print(avto1.get_info())

# 3. Kilometrni yangilash
avto1.update_km(0)

print("\n--- Yangilangandan keyin ---")

# 4. Qayta chiqarish
print(avto1.get_info())
