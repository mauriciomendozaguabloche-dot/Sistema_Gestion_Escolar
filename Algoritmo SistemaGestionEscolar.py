# SISTEMA DE GESTION ESCOLAR (version basica)

NOTA_MINIMA = 11
CLASES_SEMANA = 5
CURSOS = ["Matematica", "Comunicacion", "Ciencia y Tecnologia", "Personal Social", "Religion"]
LINEA = "----------------------------------------"

# Listas donde se guarda el registro (cada posicion es un registro completo)
reg_nombres = []
reg_cursos = []
reg_nota1 = []
reg_nota2 = []
reg_nota3 = []
reg_promedios = []
reg_asistencias = []
reg_faltas = []


# Pide un numero entero y se repite hasta que sea valido
def pedir_numero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= minimo and numero <= maximo:
                return numero
            else:
                print("Debe estar entre", minimo, "y", maximo)
        except ValueError:
            print("Debe escribir un numero entero")


print("========================================")
print("     SISTEMA DE GESTION ESCOLAR")
print("========================================")

opcion = 0
while opcion != 3:
    print("")
    print("========== MENU PRINCIPAL ==========")
    print("1. Ingresar estudiantes")
    print("2. Ver resumen del registro")
    print("3. Salir")
    print(LINEA)
    opcion = pedir_numero("Elija una opcion: ", 1, 3)

    # ---------- OPCION 1: INGRESAR ESTUDIANTES ----------
    if opcion == 1:
        otro = "si"
        while otro == "si":
            print("")
            print("========= INGRESAR ESTUDIANTE =========")
            nombre = input("Nombre del estudiante: ").strip()
            while nombre == "":
                print("El nombre no puede estar vacio")
                nombre = input("Nombre del estudiante: ").strip()
            print(LINEA)

            # Menu de cursos para este estudiante
            curso_elegido = 0
            while curso_elegido != 6:
                print("")
                print("Cursos de", nombre)
                print("1. Matematica")
                print("2. Comunicacion")
                print("3. Ciencia y Tecnologia")
                print("4. Personal Social")
                print("5. Religion")
                print("6. Terminar con este estudiante")
                print(LINEA)
                curso_elegido = pedir_numero("Elija un curso: ", 1, 6)

                if curso_elegido != 6:
                    curso = CURSOS[curso_elegido - 1]
                    print(LINEA)

                    # Revisar si ese curso ya fue registrado para este estudiante
                    ya_existe = False
                    for i in range(len(reg_nombres)):
                        if reg_nombres[i] == nombre and reg_cursos[i] == curso:
                            ya_existe = True

                    if ya_existe:
                        print("Ese curso ya fue registrado para este estudiante")
                        print(LINEA)
                    else:
                        nota1 = pedir_numero("Nota 1 de " + curso + " (0 a 20): ", 0, 20)
                        nota2 = pedir_numero("Nota 2 de " + curso + " (0 a 20): ", 0, 20)
                        nota3 = pedir_numero("Nota 3 de " + curso + " (0 a 20): ", 0, 20)
                        promedio = round((nota1 + nota2 + nota3) / 3, 2)

                        asistencias = pedir_numero("Cuantas veces asistio esta semana (0 a 5): ", 0, CLASES_SEMANA)
                        faltas = CLASES_SEMANA - asistencias

                        reg_nombres.append(nombre)
                        reg_cursos.append(curso)
                        reg_nota1.append(nota1)
                        reg_nota2.append(nota2)
                        reg_nota3.append(nota3)
                        reg_promedios.append(promedio)
                        reg_asistencias.append(asistencias)
                        reg_faltas.append(faltas)
                        print(LINEA)
                        print("Datos de", curso, "guardados")
                        print(LINEA)

                        # Preguntar si quiere seguir con este estudiante
                        seguir = input("Desea seguir anadiendo notas con este estudiante? (si/no): ").strip().lower()
                        while seguir != "si" and seguir != "no":
                            print("Escriba si o no")
                            seguir = input("Desea seguir anadiendo notas con este estudiante? (si/no): ").strip().lower()
                        print(LINEA)

                        if seguir == "no":
                            curso_elegido = 6

            otro = input("Desea ingresar otro estudiante? (si/no): ").strip().lower()
            while otro != "si" and otro != "no":
                print("Escriba si o no")
                otro = input("Desea ingresar otro estudiante? (si/no): ").strip().lower()
            print(LINEA)

    # ---------- OPCION 2: VER RESUMEN ----------
    elif opcion == 2:
        print("")
        print("======= RESUMEN DEL REGISTRO =======")
        if len(reg_nombres) == 0:
            print("Todavia no hay datos registrados")
            print(LINEA)
        else:
            for i in range(len(reg_nombres)):
                if reg_promedios[i] >= NOTA_MINIMA:
                    estado = "Aprobado"
                else:
                    estado = "Desaprobado"

                print(LINEA)
                print("Estudiante:", reg_nombres[i])
                print("Curso:", reg_cursos[i])
                print("Notas:", reg_nota1[i], "-", reg_nota2[i], "-", reg_nota3[i])
                print("Promedio:", reg_promedios[i], "-", estado)
                print("Asistencias:", reg_asistencias[i], "de", CLASES_SEMANA, "clases")
                print("Faltas:", reg_faltas[i])

            print(LINEA)
            print("Total de registros:", len(reg_nombres))
            print(LINEA)

print("")
print("Hasta luego.")