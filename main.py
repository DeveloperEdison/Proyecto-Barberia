import time

menu_corte_de_cabello = {
    "corte parejo una sola guia" : 10.000,
    "fade" : 15.000,
    "corte completo sin barba": 20.000,
    "corte completo con barba" : 25.000, 
    "barba" : 8.000
}

def display_menu():
    print("Cortes Disponibles: ")
    for style, price in menu_corte_de_cabello.items():
        print(f"- {style.title()}: ${price:.2f}")

def escojer_corte_de_cabello():
    choice = input("Escribe tu corte favorito.  ").lower()

    if choice in menu_corte_de_cabello:
        print(f"Tu escojiste {choice.title()} for ${menu_corte_de_cabello[choice]:.2f}.")
        simular_corte_de_cabello()
    else:
        print("lo siento , este corte no esta disponible. ")

def simular_corte_de_cabello():
    print("El barbero se esta preparando...")
    time.sleep(4)
    print("Empezo a realizar el corte...")
    time.sleep(4)
    print("Tu corte ha terminado , esta COOL")

def main():
    while True:
        print("-" * 30)
        print("1. MENU Cortes de cabello ")
        print("2. Escoje tu corte favorito. ")
        print("3. Salir")

        choice = input("Digita entre (1-3):")
        print("-" * 30)

        if choice =="1":
            display_menu()
        elif choice == "2":
            escojer_corte_de_cabello()
        elif choice == "3":
            print("Gracias por visitarnos :)")
            break
        else:
            print("Opcion invalida. Por favor escoje una opcion valida.  ")

if __name__ == "__main__":
    main()
