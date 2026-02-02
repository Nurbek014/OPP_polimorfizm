class Talaba:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Kurs:
    def __init__(self, kurs_name, kurs_teacher):
        self.kurs_name = kurs_name
        self.kurs_teacher = kurs_teacher
        self.talabalar_soni = 0
        self.talabalar = []

    def add(self, new_student):
        self.talabalar.append(new_student)
        self.talabalar_soni += 1

    def delete(self, student):
        if student in self.talabalar:
            self.talabalar.remove(student)
            self.talabalar_soni -= 1

    def info_kurs(self):
        return {
            "kurs_nomi": self.kurs_name,
            "oqituvchi": self.kurs_teacher,
            "talabalar_soni": self.talabalar_soni,
            "talabalar": [(t.name, t.age) for t in self.talabalar]
        }


kurs1 = Kurs("Python", "Ali")
kurs2 = Kurs("Java", "Vali")

talabalar1 = [Talaba(f"Talaba{i}", 18 + i % 5) for i in range(1, 11)]
talabalar2 = [Talaba(f"Student{i}", 19 + i % 4) for i in range(1, 11)]

for t in talabalar1:
    kurs1.add(t)

for t in talabalar2:
    kurs2.add(t)

kurs1.delete(talabalar1[0])
kurs1.delete(talabalar1[1])

kurs2.delete(talabalar2[0])
kurs2.delete(talabalar2[1])

print(kurs1.info_kurs())
print(kurs2.info_kurs())
