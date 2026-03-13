import random


def get_computer_choice() -> str:
    return random.choice(["piedra", "papel", "tijera"])


def decide_winner(user: str, computer: str) -> str:
    """Devuelve 'usuario', 'maquina' o 'empate'."""
    if user == computer:
        return "empate"

    wins = {
        "piedra": "tijera",
        "tijera": "papel",
        "papel": "piedra",
    }

    if wins[user] == computer:
        return "usuario"
    return "maquina"


def main():
    user_wins = 0
    comp_wins = 0

    while True:
        user_choice = input("Elige piedra, papel o tijera (o 'salir'): ").strip().lower()
        if user_choice in ("salir", "exit", "q"):
            print("Gracias por jugar. ¡Hasta luego!")
            break

        if user_choice not in ("piedra", "papel", "tijera"):
            print("Opción inválida. Intenta de nuevo.")
            continue

        computer_choice = get_computer_choice()
        result = decide_winner(user_choice, computer_choice)

        print(f"Tú elegiste: {user_choice}")
        print(f"Máquina eligió: {computer_choice}")

        if result == "usuario":
            user_wins += 1
            print("¡Ganaste!")
        elif result == "maquina":
            comp_wins += 1
            print("La máquina gana.")
        else:
            print("Empate.")

        print(f"Marcador -> Tú: {user_wins} | Máquina: {comp_wins}\n")


if __name__ == "__main__":
    main()
