import random


def generate_password(length: int) -> str:
    """Genera una contraseña aleatoria de la longitud dada."""

    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower = "abcdefghijklmnopqrstuvwxyz"
    digits = "0123456789"
    specials = "!@#$%"

    # Todos los caracteres posibles
    pool = upper + lower + digits + specials

    # Generar contraseña asegurando mezcla de tipos de caracteres
    password_chars = [
        random.choice(upper),
        random.choice(lower),
        random.choice(digits),
        random.choice(specials),
    ]

    # Rellenar el resto con caracteres aleatorios del pool
    password_chars += [random.choice(pool) for _ in range(length - len(password_chars))]

    # Mezclar para evitar patrones predecibles
    random.shuffle(password_chars)
    return "".join(password_chars)


def main():
    while True:
        try:
            length = int(input("Longitud de la contraseña (8-20): "))
        except ValueError:
            print("Entrada inválida. Debe ser un número entero.")
            continue

        if length < 8 or length > 20:
            print("Longitud inválida. Debe estar entre 8 y 20.")
            continue

        password = generate_password(length)
        print(f"Contraseña generada: {password}")

        again = input("¿Desea generar otra? (s/n): ").strip().lower()
        if again not in ("s", "si", "y", "yes"):
            print("Saliendo.")
            break


if __name__ == "__main__":
    main()
