def main():
    num_students = 5
    students = []  # will hold tuples of (name, age, grade)

    for i in range(1, num_students + 1):
        print(f"\nEstudiante {i}:")
        # get name
        name = input("Nombre: ").strip()

        # validate age
        while True:
            try:
                age = int(input("Edad: "))
            except ValueError:
                print("Edad inválida. Debe ser un número entero.")
                continue
            if 5 <= age <= 100:
                break
            print("Edad fuera de rango. Debe estar entre 5 y 100.")

        # validate grade
        while True:
            try:
                grade = float(input("Calificación (0-5): "))
            except ValueError:
                print("Calificación inválida. Debe ser un número entre 0 y 5.")
                continue
            if 0 <= grade <= 5:
                break
            print("Calificación fuera de rango. Debe estar entre 0 y 5.")

        students.append((name, age, grade))

    # compute results
    best = max(students, key=lambda s: s[2])
    worst = min(students, key=lambda s: s[2])
    avg = sum(s[2] for s in students) / num_students

    print("\n--- Resultados ---")
    print(f"Estudiante con mayor calificación: {best[0]} ({best[2]})")
    print(f"Estudiante con menor calificación: {worst[0]} ({worst[2]})")
    print(f"Calificación promedio: {avg:.2f}")


if __name__ == "__main__":
    main()
