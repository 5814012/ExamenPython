COSTE_POR_KILO = 24
COSTE_POR_KWH = 0.15

gramos_filamento_pp = int(input("Introduce los gramos de filamento por pieza: "))
minutos_impresion_pp = int(input("Introduce los minutos de impresion por pieza: "))
numero_pp = int(input("Introduce el numero de pieza: "))

def calcTotalTime(minutos_impresion):
    h = minutos_impresion / 60
    min = minutos_impresion % 60
    return f"{int(h)} h {min} min"

def calcPrecio(gramos_filamento):
    return COSTE_POR_KILO / 1000 * gramos_filamento

def calcPrecioLuz(minutos_impresion):
    return (minutos_impresion / 60) * 0.12 * COSTE_POR_KWH

def calcIVA():
    return (calcPrecio(gramos_filamento_pp)+calcPrecioLuz(minutos_impresion_pp))*0.21

def costePPIVA():
    return (calcPrecioLuz(minutos_impresion_pp)+calcPrecio(gramos_filamento_pp)+calcIVA())

print("=" * 20)

print(f"Coste por pieza (con IVA): {costePPIVA()} €")
print(f"Coste del lote: {costePPIVA() * numero_pp} €")
print(f"Precio de venta por pieza: {(costePPIVA()+(costePPIVA()*.30)):.2f} ({int((costePPIVA()+(costePPIVA()*.30)))} € sin centimos)")
print(f"Beneficio del lote: {((costePPIVA()*.30) * numero_pp):.2f} €")
print(f"Tiempo total: {calcTotalTime(minutos_impresion_pp*numero_pp)}")
print(f"{type(numero_pp)} {type((costePPIVA() * numero_pp))} {type((int((costePPIVA()+(costePPIVA()*.30)))))}")

print("=" * 20)