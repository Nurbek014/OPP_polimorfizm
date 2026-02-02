class Taqvim:
    def hijriyga(self, yil):
        return int((yil - 622) * 33 / 32)

    def grigoriyanga(self, yil):
        return int(yil * 32 / 33 + 622)

    def is_kabisa(self, yil):
        return yil % 400 == 0 or (yil % 4 == 0 and yil % 100 != 0)


t = Taqvim()

print(t.hijriyga(2024))
print(t.grigoriyanga(1445))
print(t.is_kabisa(2024))
print(t.is_kabisa(2023))
