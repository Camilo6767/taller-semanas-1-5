def main():
    count = 0
    total = 0
    max_num = None
    min_num = None
    even_count = 0
    odd_count = 0

    print("Ingrese números (0 para terminar)")

    while True:
        try:
            value = int(input("Número: "))
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")
            continue

        if value == 0:
            break

        count += 1
        total += value

        if max_num is None or value > max_num:
            max_num = value
        if min_num is None or value < min_num:
            min_num = value

        if value % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    print("\n--- Resultados ---")
    print(f"Cantidad total de números: {count}")
    print(f"Suma de todos: {total}")
    if count > 0:
        promedio = total / count
        print(f"Promedio: {promedio:.2f}")
        print(f"Número mayor: {max_num}")
        print(f"Número menor: {min_num}")
        print(f"Cantidad de pares: {even_count}")
        print(f"Cantidad de impares: {odd_count}")
    else:
        print("No se ingresaron números.")


if __name__ == "__main__":
    main()
