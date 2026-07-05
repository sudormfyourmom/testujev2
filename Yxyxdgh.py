import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def HeloWord(command):
   print("HeloWorld")

logo = r"""
  _________                            ___________           .__
 /   _____/ ____   ______  _  __       \__    ___/___   ____ |  |
 \_____  \ /    \ /  _ \ \/ \/ /  ______ |    | /  _ \ /  _ \|  |
 /        \   |  (  <_> )     /  /_____/ |    |(  <_> |  <_> )  |__
/_______  /___|  /\____/ \/\_/           |____| \____/ \____/|____/
        \/     \/                                              0.1v
"""

while True:
    clear()
    print(logo)
    print("[1] Dodaj")
    print("[2] Opcja 2")
    print("[3] Wyj [cie")

    opcja = input("Wybór > ")

    if opcja == "1":
        HeloWord(print)
    elif opcja == "2":
        print("Wybrano opcj Y 2.")


    elif opcja == "3":
        print("Do widzenia!")
        break

    else:
        print("Niepoprawny wybór!")

    print("=" * 71)
    input("Naci [nij Enter, aby wróci G do menu...
