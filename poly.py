
# 1."Hayvon" klassidan "Qush" va "Baliq" klasslarini yaratib, polimorfizm orqali har xil harakatlanishini yozing.
class Hayvon:
    def harakat(self):
        return f"BU hayvonn yuradi"
hayvon1=Hayvon()
class Qush(Hayvon):
    def harakat(self):
        return f'Bu hayvon uchadi'
qush1=Qush()
print(qush1.harakat())
class Baliq(Hayvon):
    def harakat(self):
        return f"Bu hayvon suzadi"
baliq1=Baliq()
print(baliq1.harakat())
# 2."Texnika" klassidan "Telefon" va "Kompyuter" klasslarini yaratib, polimorfizm orqali ishlash metodini yozing.
class Texnika:
    def ishlashi(self):
        return f" "
class Telafon(Texnika):
    def ishlashi(self):
        return f" bu texnika olib yurishga oson"
telefon1=Telafon()
print(telefon1.ishlashi())
class Kompyuter(Texnika):
    def ishlashi(self):
        return f"BU texnikani oldingda  olib yurish imkoni yoq"
kompyuter1=Texnika()
print(kompyuter1.ishlashi())
# 3."O‘quvchi" klassidan "Talaba" va "Maktab o‘quvchisi" klasslarini yaratib, ularning o‘qish metodini polimorfizm orqali yozing.
class Oquvchi:
    def oqishi(self):
        return "oqimaydi"
class Talaba(Oquvchi):
    def oqishi(self):
        return "Talaba"
talaba1=Talaba()
print(talaba1.oqishi())
class Maktab(Oquvchi):
    def oqishi(self):
        return "Maktab oquvchisi"
maktab1=Maktab()
print(maktab1.oqishi())
# 4."Meva" klassidan "Olma" va "Banan" klasslarini yaratib, polimorfizm orqali ta’mini ifodalovchi metod yozing.
class Meva:
    def tami(self):
        pass
class Olma(Meva):
    def tami(self):
        return " tami shirin"
class Limon(Meva):
    def tami(self):
        return "Tami nordon"
limon=Limon()
print(limon.tami())
# 5.Turli sinflarda bir xil nomdagi metodlar bilan ishlaydigan dastur yozing va ularning qanday ishlashini tushuntiring.
class Fotball_player:
    def __init__(self,transfer,oylik):
        self.transfer=transfer
        self.oylik=oylik
    def narxi(self):
        return self.transfer+self.oylik
class Player(Fotball_player):
    def __init__(self, transfer, oylik):
        super().__init__(transfer, oylik)
    def narxi(self):
        return super().narxi()
player1=Player(65000000,150000)
print(player1.narxi())