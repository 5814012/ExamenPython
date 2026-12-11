recargas = 0
energia_total = 0
recaudacion = 0

recargas_mas_cara = 0

def calcImporteString(precio_kWh, kWh, importe):
    return f"Importe {(kWh*precio_kWh+importe):.2f} € ({precio_kWh:.2f} €/kWh, conexion {importe:.2f} €)"

for i in range(5):
    kWh = 0
    try:
        print("-" * 20)
        kWh_test = input(f"Recarga {i+1}. kWh cargados (o 'fin'): ")
        if kWh_test == "fin": break

        kWh = int(kWh_test)

        if kWh < 0: raise ValueError

        precio_kWh = .45

        if int(kWh) > 50:
            precio_kWh = .35
        elif int(kWh) > 20:
            precio_kWh = .40
        else:
            precio_kWh = .45

        opcion = input("¿Tiene la app municipal? (s/n): ")

        importe = 0

        if opcion == "s":
            importe = 0.00
        else:
            importe = 1.50

        print(calcImporteString(precio_kWh, int(kWh), importe))

        recargas = recargas + 1

        energia_total = energia_total + int(kWh)
        recaudacion = recaudacion + (int(kWh) * precio_kWh + importe)

        if (int(kWh) * precio_kWh + importe) > recargas_mas_cara:
            recargas_mas_cara = (int(kWh) * precio_kWh + importe)
    except ValueError as e:
        print(f"Dato incorrecto: los kWh deben ser un numero mayor que 0.")
        pass






print(f"Se ha alcanzado el maximo de 5 recargas.")
print(f"Regarcas: {recargas}")
print(f"Energia total: {energia_total:.2f} kWh")
print(f"Recaudacion: {recaudacion:.2f} €")
if recaudacion != 0:
    print(f"Importe medio: {(recaudacion/recargas):.2f} €")
else:
    print(f"Importe medio: 0.00 €")
print(f"Recarga mas cara: {recargas_mas_cara} €")