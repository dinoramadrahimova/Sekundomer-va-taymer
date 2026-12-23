import os
import time
from datetime import datetime

FAYL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tarix.txt")


def vaqt_formati(soniya):
    daqiqa, soniya = divmod(soniya, 60)
    soat, daqiqa = divmod(int(daqiqa), 60)
    return f"{soat:02}:{daqiqa:02}:{soniya:05.2f}"


class Tarix:
    """Natijalarni faylga yozadi va o'qiydi."""

    def __init__(self, fayl):
        self.fayl = fayl

    def yozish(self, tur, soniya):
        sana = datetime.now().strftime("%Y-%m-%d %H:%M")
        with open(self.fayl, "a", encoding="utf-8") as f:
            f.write(f"{sana} | {tur} | {vaqt_formati(soniya)}\n")

    def korsatish(self):
        try:
            with open(self.fayl, "r", encoding="utf-8") as f:
                matn = f.read()
        except FileNotFoundError:
            matn = ""
        print(matn or "Tarix bo'sh.")

    def tozalash(self):
        with open(self.fayl, "w", encoding="utf-8"):
            pass


class Sekundomer:
    def __init__(self):
        self.boshlangan = None

    def boshlash(self):
        # monotonic() kompyuter soati o'zgarsa ham to'g'ri o'lchaydi
        self.boshlangan = time.monotonic()

    def otgan_vaqt(self):
        return time.monotonic() - self.boshlangan

    def ishlatish(self):
        input("Boshlash uchun Enter bosing...")
        self.boshlash()
        aylana = 0
        while True:
            buyruq = input("Enter - aylana vaqti, s - to'xtatish: ")
            if buyruq.strip().lower() == "s":
                break
            aylana += 1
            print(f"{aylana}-aylana: {vaqt_formati(self.otgan_vaqt())}")
        natija = self.otgan_vaqt()
        print(f"Umumiy vaqt: {vaqt_formati(natija)}")
        return natija


class Taymer:
    def __init__(self, soniya):
        self.soniya = soniya

    def ishlatish(self):
        """Tugasa True, Ctrl+C bilan to'xtatilsa False qaytaradi."""
        tugash = time.monotonic() + self.soniya
        print("To'xtatish uchun Ctrl+C bosing.")
        try:
            while (qoldi := tugash - time.monotonic()) > 0:
                print(f"\rQoldi: {vaqt_formati(qoldi)}", end="", flush=True)
                time.sleep(min(0.1, qoldi))
        except KeyboardInterrupt:
            print("\nTaymer to'xtatildi.")
            return False
        print("\rVaqt tugadi!        \a")
        return True


def son_kiritish(xabar):
    while True:
        try:
            son = int(input(xabar) or 0)
            if son >= 0:
                return son
        except ValueError:
            pass
        print("Musbat butun son kiriting.")


def main():
    tarix = Tarix(FAYL)

    while True:
        print("\n1. Sekundomer\n2. Taymer\n3. Tarix\n4. Tarixni tozalash\n0. Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            tarix.yozish("Sekundomer", Sekundomer().ishlatish())
        elif tanlov == "2":
            soniya = son_kiritish("Daqiqa: ") * 60 + son_kiritish("Soniya: ")
            if soniya == 0:
                print("Vaqt 0 dan katta bo'lishi kerak.")
            elif Taymer(soniya).ishlatish():
                tarix.yozish("Taymer", soniya)
        elif tanlov == "3":
            tarix.korsatish()
        elif tanlov == "4":
            tarix.tozalash()
            print("Tarix tozalandi.")
        elif tanlov == "0":
            break
        else:
            print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    main()
