# Reto cap. 7: estadísticas de notas
notas = []

while True:
    nota = float(input("Nota (-1 para terminar): "))
    if nota == -1:
        break
    notas.append(nota)

if len(notas) == 0:
    print("No escribiste ninguna nota.")
else:
    promedio = sum(notas) / len(notas)
    aprobaron = 0
    for n in notas:
        if n >= 70:
            aprobaron += 1
    reprobaron = len(notas) - aprobaron

    print(f"Cantidad de notas: {len(notas)}")
    print(f"Promedio: {promedio:.1f}")
    print(f"Aprobaron: {aprobaron}")
    print(f"Reprobaron: {reprobaron}")
