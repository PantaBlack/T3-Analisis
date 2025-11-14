lab = [
    [1,    1,   1,   1,  99,   1,   1,   1,   1],
    [1,   99,  99,   1,  99,   1,  99,   1,  99],
    [1,    1,  99,   1,   1,   1,  99,   1,  99],
    [99,   1,  99,   1,  99,  99,  99,   1,  99],
    [1,    1,  99,  -1,   1,   1,   1,   3,  99],
    [-2,  99,  99,   1,  99,  99,  99,   1,   1],
    [1,   99,   1,  -1,   1,   1,   1,   1,  99],
    [1,   99,  99,  99,  99,   2,  99,   1,  99],
    [1,    1,   3,   1,   1,   1,  99,   1,   1]
]

pos_inicio = (0, 8)
pos_fin    = (8, 0)

ruta = [["0" for _ in range(9)] for _ in range(9)]

direcciones = [(0, -1),(1, 0),(-1, 0),(0, 1)]

def celda_valida(fila, col):
    return 0 <= fila < 9 and 0 <= col < 9 and lab[fila][col] != 99

def buscar_camino(f, c, energia):
    if (f, c) == pos_fin:
        ruta[f][c] = "X"
        return True

    ruta[f][c] = "X"

    for d_f, d_c in direcciones:
        nf, nc = f + d_f, c + d_c

        if celda_valida(nf, nc) and ruta[nf][nc] == "0":
            costo = lab[nf][nc]
            energia_restante = energia

            if (nf, nc) != pos_fin:
                if costo > 0:
                    energia_restante -= costo
                elif costo < 0:
                    energia_restante -= costo

            if energia_restante >= 0:
                if buscar_camino(nf, nc, energia_restante):
                    return True

    ruta[f][c] = "0"
    return False

print("Matriz original del laberinto:\n")
for fila in lab:
    print(fila)

energia_inicial = 18
exito = buscar_camino(pos_inicio[0], pos_inicio[1], energia_inicial)

if exito:
    print("Camino encontrado correctamente\n")
else:
    print("No se encontro el camino\n")

print("Matriz del camino encontrado\n")
for fila in ruta:
    print(fila)
