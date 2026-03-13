def main():
    balance = 1000.0

    while True:
        print("\n--- Cajero Automático ---")
        print("1. Ver saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")
        option = input("Seleccione una opción: ").strip()

        if option == "1":
            print(f"Saldo actual: ${balance:.2f}")
        elif option == "2":
            try:
                amount = float(input("Monto a depositar: "))
            except ValueError:
                print("Entrada inválida. Debe ser un número.")
                continue
            if amount <= 0:
                print("El monto debe ser positivo.")
                continue
            balance += amount
            print(f"Depósito exitoso. Nuevo saldo: ${balance:.2f}")
        elif option == "3":
            try:
                amount = float(input("Monto a retirar: "))
            except ValueError:
                print("Entrada inválida. Debe ser un número.")
                continue
            if amount <= 0:
                print("El monto debe ser positivo.")
                continue
            if amount > balance:
                print("Saldo insuficiente.")
                continue
            balance -= amount
            print(f"Retiro exitoso. Nuevo saldo: ${balance:.2f}")
        elif option == "4":
            print("Gracias por usar el cajero. Hasta luego.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
