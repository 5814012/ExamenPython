COSTE_POR_KILO = 24
COSTE_POR_KWH = 0.15

gramos_filamento = int(input("Introduce los gramos de filamento: "))
minutos_impresion = int(input("Introduce los minutos de impresion: "))

def calcTotalTime(minutos_impresion):
    h = minutos_impresion / 60
    min = minutos_impresion % 60
    return f"{int(h)} h {min} min"

def calcPrecio(gramos_filamento):
    return COSTE_POR_KILO / 1000 * gramos_filamento

def calcPrecioLuz(minutos_impresion):
    return (minutos_impresion / 60) * 0.12 * COSTE_POR_KWH

def calcIVA():
    return (calcPrecio(gramos_filamento)+calcPrecioLuz(minutos_impresion))*0.21

print("=" * 20)

print(f"Tiempo: {calcTotalTime(minutos_impresion)}")
print(f"Material: {calcPrecio(gramos_filamento)} €")
print(f"Electricidad: {calcPrecioLuz(minutos_impresion)} €")
print(f"IVA (21 %): {calcIVA()} €")
print(f"Total: {(calcPrecioLuz(minutos_impresion)+calcPrecio(gramos_filamento)+calcIVA())} €")
print(f"¿Impresion larga? {(minutos_impresion > 240)}")

print("=" * 20)