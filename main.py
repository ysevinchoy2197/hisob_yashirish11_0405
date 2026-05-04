# 8-misol
class Bak:
    def __init__(self, sigim, yoqilgi):
        self.sigim = sigim
        self.yoqilgi = yoqilgi

    def quyish(self, litr):
        self.yoqilgi += litr

    def sarflash(self, litr):
        self.yoqilgi -= litr

    def info(self):
        print(self.sigim, self.yoqilgi)

b1 = Bak(120, 230)
b1.info()

