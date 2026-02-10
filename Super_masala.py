class Obuna:
    """Asosiy obuna klassi"""
    
    def __init__(self, foydalanuvchi, asosiy_narx):
        self.foydalanuvchi = foydalanuvchi
        self.asosiy_narx = asosiy_narx
    
    def oylik_tolov(self):
        """Oylik to'lovni qaytaradi"""
        return self.asosiy_narx
    
    def tavsif(self):
        """Obuna haqida ma'lumot"""
        return f"Foydalanuvchi: {self.foydalanuvchi}, Tarif: Oddiy, Oylik to'lov: {self.oylik_tolov():_} so'm"


class TalabaObunasi(Obuna):
    """Talabalar uchun chegirmali obuna"""
    
    def __init__(self, foydalanuvchi, asosiy_narx, talaba_id):
        super().__init__(foydalanuvchi, asosiy_narx)
        self.talaba_id = talaba_id
    
    def oylik_tolov(self):
        """30% chegirma bilan oylik to'lov"""
        asosiy_tolov = super().oylik_tolov()
        chegirma = asosiy_tolov * 0.30
        return asosiy_tolov - chegirma
    
    def tavsif(self):
        """Talaba obunasi haqida ma'lumot"""
        return f"Foydalanuvchi: {self.foydalanuvchi}, Tarif: Talaba, Talaba ID: {self.talaba_id}, Oylik to'lov: {self.oylik_tolov():_} so'm"


class OilaviyObuna(Obuna):
    """Bir nechta ekran uchun oilaviy obuna"""
    
    def __init__(self, foydalanuvchi, asosiy_narx, ekranlar_soni):
        super().__init__(foydalanuvchi, asosiy_narx)
        self.ekranlar_soni = ekranlar_soni
    
    def oylik_tolov(self):
        """Ekranlar soniga qarab to'lovni hisoblash"""
        asosiy_tolov = super().oylik_tolov()
        
        if self.ekranlar_soni == 1:
            return asosiy_tolov
        else:
            # Har bir qo'shimcha ekran uchun +20%
            qoshimcha_ekranlar = self.ekranlar_soni - 1
            koeffitsient = 1 + (0.2 * qoshimcha_ekranlar)
            return asosiy_tolov * koeffitsient
    
    def tavsif(self):
        """Oilaviy obuna haqida ma'lumot"""
        return f"Foydalanuvchi: {self.foydalanuvchi}, Tarif: Oilaviy, Ekranlar: {self.ekranlar_soni}, Oylik to'lov: {self.oylik_tolov():_} so'm"


def umumiy_oylik(obunalar):
    """Barcha obunalar uchun umumiy oylik to'lovni hisoblash (polimorfizm)"""
    jami = 0
    for obuna in obunalar:
        jami += obuna.oylik_tolov()
    return jami


# Namuna
o1 = Obuna("Ali", 100_000)
o2 = TalabaObunasi("Olim", 100_000, "T-001")
o3 = OilaviyObuna("Ibrohim", 100_000, 3)

print(o1.tavsif())
print(o2.tavsif())
print(o3.tavsif())

obunalar = [o1, o2, o3]
print("Umumiy oylik to'lov:", umumiy_oylik(obunalar))
