import random
from typing import List, Tuple, Optional


class Passazhir:
    def __init__(self, imya: str, familiya: str, otchestvo: str,
                 otpravlenie: str, naznachenie: str):
        self.imya = imya
        self.familiya = familiya
        self.otchestvo = otchestvo
        self.dengi = random.randint(500, 5000)
        self.bonus_bally = random.randint(0, 100)
        self.otpravlenie = otpravlenie
        self.naznachenie = naznachenie

    def predelnye_sredstva(self) -> float:
        return self.dengi + self.bonus_bally


class Elektrichka:
    def __init__(self, nomer_marshruta: int, stoimost_bileta: float,
                 marshrut: List[str], periodichnost: List[int],
                 stoimosti_do_stancii: List[float]):
        self.nomer_marshruta = nomer_marshruta
        self.stoimost_bileta = stoimost_bileta
        self.marshrut = marshrut
        self.periodichnost = periodichnost
        self.stoimosti_do_stancii = stoimosti_do_stancii

    def vremya_v_puti(self, otpravlenie: str, naznachenie: str) -> int:
        try:
            idx_start = self.marshrut.index(otpravlenie)
            idx_end = self.marshrut.index(naznachenie)
            if idx_start >= idx_end:
                return 1000
            return sum(self.periodichnost[idx_start:idx_end])
        except ValueError:
            return 1000

    def stoimost_bileta_do(self, otpravlenie: str, naznachenie: str) -> float:
        try:
            idx_start = self.marshrut.index(otpravlenie)
            idx_end = self.marshrut.index(naznachenie)
            if idx_start >= idx_end:
                return 1000
            return self.stoimosti_do_stancii[idx_end] - self.stoimosti_do_stancii[idx_start]
        except ValueError:
            return 1000


class Poezdka:
    def __init__(self):
        self.nomer_marshruta = None
        self.fio = None
        self.marshrut_poezdki = []
        self.vremya_poezdki = 0
        self.stoimost_poezdki = 0

    @staticmethod
    def mozhno_poekhat(passazhir: Passazhir, elektrichka: Elektrichka,
                       minimalnoe_vremya: int) -> Tuple[bool, Optional['Poezdka']]:

        if passazhir.otpravlenie not in elektrichka.marshrut:
            return False, None

        if passazhir.naznachenie not in elektrichka.marshrut:
            return False, None

        idx_start = elektrichka.marshrut.index(passazhir.otpravlenie)
        idx_end = elektrichka.marshrut.index(passazhir.naznachenie)

        if idx_start >= idx_end:
            return False, None

        vremya = elektrichka.vremya_v_puti(passazhir.otpravlenie, passazhir.naznachenie)
        stoimost = elektrichka.stoimost_bileta_do(passazhir.otpravlenie, passazhir.naznachenie)

        if vremya > minimalnoe_vremya:
            return False, None

        if stoimost > passazhir.predelnye_sredstva():
            return False, None

        poezdka = Poezdka()
        poezdka.nomer_marshruta = elektrichka.nomer_marshruta
        poezdka.fio = f"{passazhir.familiya} {passazhir.imya} {passazhir.otchestvo}"
        poezdka.marshrut_poezdki = elektrichka.marshrut[idx_start:idx_end + 1]
        poezdka.vremya_poezdki = vremya
        poezdka.stoimost_poezdki = stoimost

        ostatok_bonusov = max(0, passazhir.bonus_bally - stoimost)
        spisanie_s_deneg = max(0, stoimost - passazhir.bonus_bally)

        passazhir.bonus_bally = int(ostatok_bonusov)
        passazhir.dengi -= spisanie_s_deneg

        return True, poezdka


def sozdat_elektrichki() -> List[Elektrichka]:
    elektrichki = []

    marshrut1 = ["Москва", "Мытищи", "Пушкино", "Софрино", "Хотьково", "Сергиев Посад"]
    periodichnost1 = [25, 20, 15, 10, 15]
    stoimosti1 = [0, 120, 200, 260, 300, 350]
    elektrichki.append(Elektrichka(101, 350, marshrut1, periodichnost1, stoimosti1))

    marshrut2 = ["Санкт-Петербург", "Зеленогорск", "Выборг"]
    periodichnost2 = [60, 75]
    stoimosti2 = [0, 300, 650]
    elektrichki.append(Elektrichka(202, 650, marshrut2, periodichnost2, stoimosti2))

    marshrut3 = ["Москва", "Балашиха", "Электроугли", "Павловский Посад", "Орехово-Зуево"]
    periodichnost3 = [20, 25, 30, 25]
    stoimosti3 = [0, 100, 180, 250, 320]
    elektrichki.append(Elektrichka(303, 320, marshrut3, periodichnost3, stoimosti3))

    marshrut4 = ["Москва", "Одинцово", "Голицыно", "Кубинка", "Можайск"]
    periodichnost4 = [25, 20, 15, 35]
    stoimosti4 = [0, 110, 190, 250, 350]
    elektrichki.append(Elektrichka(404, 350, marshrut4, periodichnost4, stoimosti4))

    marshrut5 = ["Москва", "Монино", "Фрязево", "Ногинск", "Электросталь"]
    periodichnost5 = [35, 20, 25, 20]
    stoimosti5 = [0, 130, 200, 260, 300]
    elektrichki.append(Elektrichka(505, 300, marshrut5, periodichnost5, stoimosti5))

    return elektrichki


def main():
    elektrichki = sozdat_elektrichki()

    print("Введите данные пассажира:")
    imya = input("Имя: ")
    familiya = input("Фамилия: ")
    otchestvo = input("Отчество: ")
    otpravlenie = input("Станция отправления: ")
    naznachenie = input("Станция назначения: ")

    passazhir = Passazhir(imya, familiya, otchestvo, otpravlenie, naznachenie)

    print("\nИнформация о пассажире:")
    print(f"ФИО: {passazhir.familiya} {passazhir.imya} {passazhir.otchestvo}")
    print(f"Деньги: {passazhir.dengi}")
    print(f"Бонусы: {passazhir.bonus_bally}")
    print(f"Маршрут: {passazhir.otpravlenie} -> {passazhir.naznachenie}")

    minimalnoe_vremya = 1000
    for el in elektrichki:
        vremya = el.vremya_v_puti(otpravlenie, naznachenie)
        stoimost = el.stoimost_bileta_do(otpravlenie, naznachenie)

        if vremya < 1000 and stoimost < 1000:
            if passazhir.predelnye_sredstva() >= stoimost:
                if vremya < minimalnoe_vremya:
                    minimalnoe_vremya = vremya

    poezdka = None
    for el in elektrichki:
        success, result = Poezdka.mozhno_poekhat(passazhir, el, minimalnoe_vremya)
        if success:
            poezdka = result
            break

    if poezdka:
        print("\nБилет оформлен:")
        print(f"Номер маршрута: {poezdka.nomer_marshruta}")
        print(f"Пассажир: {poezdka.fio}")
        print(f"Маршрут поездки: {' -> '.join(poezdka.marshrut_poezdki)}")
        print(f"Время поездки: {poezdka.vremya_poezdki} минут")
        print(f"Стоимость поездки: {poezdka.stoimost_poezdki}")

        print("\nОстаток средств:")
        print(f"Деньги: {passazhir.dengi}")
        print(f"Бонусы: {passazhir.bonus_bally}")
    else:
        print("\nПоездка невозможна")


if __name__ == "__main__":
    main()