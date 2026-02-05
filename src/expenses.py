import csv
from datetime import datetime

def validate_month(month):
   if len(month) != 7:
      return False
   
   year, sep, m = month.partition("-")

   if sep != "-":
      return False
   
   if not year.isdigit() or not m.isdigit():
      return False
   
   year = int(year)
   m = int(m)

   if year < 1900 or m < 1 or m > 12:
      return False
   
   return True

def add_expense():
    print("===CARGA DE NUEVO GASTO===")

    
    while True:
        fecha = input("Fecha (YYYY-MM-DD): ")
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
            break
        except ValueError:
            print("Fecha inválida. Usá formato YYYY-MM-DD.")

    
    descripcion = input("Descripción: ").strip().lower()
    categoria = input("Categoría: ").strip().lower()

    while not descripcion:
        descripcion = input("Descripción (no puede estar vacía): ").strip().lower()

    while not categoria:
        categoria = input("Categoría (no puede estar vacía): ").strip().lower()

    
    while True:
        try:
            precio = float(input("Precio: "))
            if precio <= 0:
                raise ValueError
            break
        except ValueError:
            print("Precio inválido. Ingresá un número mayor a 0.")

    
    while True:
        try:
            cantidad = int(input("Cantidad: "))
            if cantidad <= 0 or cantidad > 1000:
                raise ValueError
            break
        except ValueError:
            print("Cantidad inválida (1 a 1000).")

    with open("data/gastos.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([fecha, descripcion, categoria, precio, cantidad])

    print("Gasto agregado correctamente")

def read_expenses():

   print("===LISTADO DE GASTOS===")

   try:
      with open("data/gastos.csv", mode="r", encoding="utf-8") as file:
         reader = csv.reader(file)
         next(reader)

         for row in reader:
            fecha, descripcion, categoria, precio, cantidad = row

            fecha = fecha.strip()
            descripcion = descripcion.strip().lower()
            categoria = categoria.strip().lower()
            precio = float(precio)
            cantidad = int(cantidad)
            print(f"{fecha} | {descripcion} | {categoria} | ${precio} x {cantidad}")

   except FileNotFoundError:
      print("No hay gastos cargados todavía.")

def total_by_category():
   totals = {}

   try:
      with open("data/gastos.csv", mode="r", encoding="utf-8") as file:
         reader = csv.reader(file)
         next(reader)

         for row in reader:
            fecha, descripcion, categoria, precio, cantidad = row

            fecha = fecha.strip()
            descripcion = descripcion.strip().lower()
            categoria = categoria.strip().lower()
            precio = float(precio)
            cantidad = int(cantidad)

            total_gasto = float(precio) * int(cantidad)

            if categoria in totals:
               totals[categoria] += total_gasto
            else:
               totals[categoria] = total_gasto

      print("===TOTAL POR CATEGORIA===")
      for categoria, total in totals.items():
         print(f"{categoria}: ${round(total, 2)}")
   
   except FileNotFoundError:
      print("No hay gastos cargados todavía.")

def inflation_between_months(month_1, month_2):
   total_month_1 = 0
   total_month_2 = 0

   try:
      with open("data/gastos.csv", mode="r", encoding="utf-8") as file:
         reader = csv.reader(file)
         next(reader)

         for row in reader:
            fecha, _, _, precio, cantidad = row
            mes = fecha[:7]

            gasto = float(precio) * int(cantidad)

            if mes == month_1:
               total_month_1 += gasto
            elif mes == month_2:
               total_month_2 += gasto

   except FileNotFoundError:
      print("No hay gastos cargados todavía.")
   
   if total_month_1 == 0:
      print("No hay gastos para el primer mes.")
      return
   
   inflacion = ((total_month_2 - total_month_1) / total_month_1) * 100
   print(f"Inflación personal de {month_1} a {month_2}: {round(inflacion, 2)}%")

def total_spending_by_month(month):
   total = 0

   try:
      with open("data/gastos.csv", mode="r", encoding="utf-8") as file:
         reader = csv.reader(file)
         next(reader)

         for row in reader:
            fecha, descripcion, categoria, precio, cantidad = row

            fecha = fecha.strip()
            descripcion = descripcion.strip().lower()
            categoria = categoria.strip().lower()
            precio = float(precio)
            cantidad = int(cantidad)

            try:
               datetime.strptime(fecha, "%Y-%m-%d")
            except ValueError:
               continue

            if fecha[:7] == month:
               total += float(precio) * int(cantidad)
       

   except FileNotFoundError:
      print("No hay gastos cargados todavía.")
      return 0
   
   return total

def spending_variation_between_months(month_1, month_2):
   total_1 = total_spending_by_month(month_1)
   total_2 = total_spending_by_month(month_2)

   if total_1 == 0:
      print("No hay gastos para el primer mes.")
      return
   
   diferencia = total_2 - total_1
   variacion = (diferencia / total_1) * 100

   print("===VARIACIÓN DE GASTO TOTAL===")
   print(f"{month_1}: ${round(total_1, 2)}")
   print(f"{month_2}: ${round(total_2, 2)}")
   print(f"Diferencia: ${round(diferencia, 2)}")
   print(f"Variación: {round(variacion, 2)} %")