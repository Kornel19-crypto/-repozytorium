# main.py

import random
import time

print("=" * 60)
print("🚀 SYMULATOR MISJI ŁAZIKA NA MARSIE 🚀")
print("=" * 60)

# =========================
# PARAMETRY POCZĄTKOWE
# =========================

nazwa = input("Podaj nazwę łazika: ")

# Pozycja startowa
while True:
    try:
        x = int(input("Podaj pozycję startową X (-10 do 10): "))
        y = int(input("Podaj pozycję startową Y (-10 do 10): "))

        if -10 <= x <= 10 and -10 <= y <= 10:
            break
        else:
            print("Pozycja musi być w granicach świata.")
    except:
        print("Podaj poprawne liczby.")

# Energia
while True:
    try:
        energia = int(input("Podaj początkową energię łazika (50-150): "))

        if 50 <= energia <= 150:
            break
        else:
            print("Energia musi być od 50 do 150.")
    except:
        print("To musi być liczba.")

cel = 5

print("\nCEL MISJI:")
print("Zbierz 5 próbek minerałów.")
print("Świat ma granice od -10 do 10.")
print("Jeśli energia spadnie do 0 -> koniec misji.")

input("\nNaciśnij ENTER aby rozpocząć misję...")

# =========================
# ZMIENNE
# =========================

probki = 0
krok = 0
naprawy = 0

# =========================
# GŁÓWNA PĘTLA
# =========================

while energia > 0 and probki < cel:

    krok += 1

    print("\n" + "=" * 60)
    print(f"KROK {krok}")
    print("=" * 60)

    print(f"📍 Aktualna pozycja: ({x}, {y})")
    print(f"⚡ Energia: {energia}")
    print(f"🪨 Próbki: {probki}/{cel}")

    print("\nWybierz kierunek ruchu:")
    print("W - góra")
    print("S - dół")
    print("A - lewo")
    print("D - prawo")

    ruch = input("Twój ruch: ").lower()

    nowy_x = x
    nowy_y = y

    # =========================
    # RUCH
    # =========================

    if ruch == "w":
        nowy_y += 1

    elif ruch == "s":
        nowy_y -= 1

    elif ruch == "a":
        nowy_x -= 1

    elif ruch == "d":
        nowy_x += 1

    else:
        print("❌ Niepoprawny ruch.")
        continue

    # =========================
    # GRANICE ŚWIATA
    # =========================

    if nowy_x < -10 or nowy_x > 10 or nowy_y < -10 or nowy_y > 10:
        print("⛔ Nie możesz wyjechać poza mapę!")
        continue

    # Zatwierdzenie ruchu
    x = nowy_x
    y = nowy_y

    energia -= 5

    print(f"\nŁazik przemieścił się na ({x}, {y})")
    print("-5 energii za ruch")

    # =========================
    # LOSOWE ZDARZENIE
    # =========================

    zdarzenie = random.randint(1, 5)

    # 1 - BURZA
    if zdarzenie == 1:
        strata = random.randint(5, 15)
        energia -= strata

        print("\n🌪 BURZA PIASKOWA!")
        print(f"Strata energii: {strata}")

    # 2 - MINERAŁY
    elif zdarzenie == 2:
        probki += 1

        print("\n🪨 Znaleziono próbkę minerałów!")
        print("+1 próbka")

    # 3 - AWARIA
    elif zdarzenie == 3:
        energia -= 10
        naprawy += 1

        print("\n🔧 Awaria koła!")
        print("-10 energii na naprawę")

    # 4 - STACJA ŁADOWANIA
    elif zdarzenie == 4:
        bonus = random.randint(10, 20)
        energia += bonus

        print("\n🔋 Znaleziono stację ładowania!")
        print(f"+{bonus} energii")

    # 5 - SPOKOJNY TEREN
    else:
        print("\n🛰 Spokojny teren. Brak zdarzeń.")

    # zabezpieczenie
    if energia < 0:
        energia = 0

    time.sleep(1)

# =========================
# KONIEC MISJI
# =========================

print("\n" + "=" * 60)
print("🏁 KONIEC MISJI")
print("=" * 60)

if probki >= cel:
    print("✅ Misja zakończona sukcesem!")
    print("Zebrano wszystkie próbki.")
else:
    print("❌ Łazikowi zabrakło energii.")

# =========================
# RAPORT
# =========================

print("\n📋 RAPORT MISJI")
print("-" * 40)

print(f"Nazwa łazika: {nazwa}")
print(f"Liczba kroków: {krok}")
print(f"Końcowa pozycja: ({x}, {y})")
print(f"Pozostała energia: {energia}")
print(f"Zebrane próbki: {probki}")
print(f"Liczba napraw: {naprawy}")

print("\nDziękujemy za udział w misji marsjańskiej 🚀")
