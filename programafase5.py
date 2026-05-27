# Kely Jhojana Mendez Erazo
# grupo 213022A_2201
# fundamentos de programacion
# Código Fuente: autoría propia

# Matriz con datos de sesiones
# [ID Cliente, Duración en segundos, Cantidad de clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 70, 1]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Informe final
print("==== INFORME DE COMPROMISO ====\n")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    nivel = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Duración:", duracion, "segundos")
    print("Clics:", clics)
    print("Nivel de compromiso:", nivel)
    print("----------------------------")