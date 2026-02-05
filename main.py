from src.expenses import (
    add_expense,
    read_expenses,
    total_by_category,
    inflation_between_months,
    total_spending_by_month,
    spending_variation_between_months,
    validate_month,
)


def main():
    while True:
        print("\n--- FRIPEAR 1.0 ---")
        print("*La verdadera inflación es la de tu bolsillo*")
        print("1 - Agregar gasto")
        print("2 - Ver gastos")
        print("3 - Total por categoría")
        print("4 - Inflación personal entre meses")
        print("5 - Variación de gasto total")
        print("0 - Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "0":
            print("Hasta luego 👋")
            break

    if opcion == "1":
        add_expense()

    elif opcion == "2":
        read_expenses()

    elif opcion == "3":
        total_by_category()

    elif opcion == "4":
        while True:
            m1 = input("Mes inicial (YYYY-MM): ")
            if validate_month(m1):
                break
            print("Mes inválido. Usá formato YYYY-MM.")

        while True:
            m2 = input("Mes final (YYYY-MM): ")
            if validate_month(m2):
                break
            print("Mes inválido. Usá formato YYYY-MM.")

        if m2 < m1:
            print("El mes final no puede ser anterior al mes inicial.")
            return

        inflation_between_months(m1, m2)

    elif opcion == "5":
        while True:
            m1 = input("Mes inicial (YYYY-MM): ")
            if validate_month(m1):
                break
            print("Mes inválido. Usá formato YYYY-MM.")

        while True:
            m2 = input("Mes final (YYYY-MM): ")
            if validate_month(m2):
                break
            print("Mes inválido. Usá formato YYYY-MM.")

        if m2 < m1:
            print("El mes final no puede ser anterior al mes inicial.")
            return

        spending_variation_between_months(m1, m2)

    else:
        print("Opción inválida")


if __name__ == "__main__":
    main()

