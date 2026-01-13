"""from funciones import * # estoy importando el modulo de funciones, lo que hace el * es decirle que quiero importar todo del modulo
funciones se refiere al otro archivo que cree llamado funciones.py
"""
# pero el maestro del curso va usar la siguiente porque dice que la anteriro no es la mejor

import funciones as fn # "as" significa como, estoy nombrando el modulo funciones como yo quiera para llamarlo luego en el codigo


# bucle que repita el menu una y otra vez para ir eligiendo que hacer sin que se cierre el programa

while True:
# MENU INTERFAZ DE USUARIO

    print("\n APLICACION TO DO \n")

    print("1. añadir tarea")
    print("2. ver tareas")
    print("3. marcar tarea como completada")
    print("4. eliminar tarea")
    print("5. salir del programa")

    print("\n")

    # Entrada de datos
    opcion = input("ingresa alguna de las opciones: ")
    
    print("\n")

    # menu de opciones
    match opcion:
        case "1":
            fn.agregar_tarea(fn.tareas) # asi se enlaza una funcion del modulo funciones, fn es como lo llame y el punto para usar la funcion que necesito
        case "2":
            fn.ver_tareas(fn.tareas) # dentro de la funcion agregamos la lista que se llama tareas
        case "3":
            fn.tarea_completada(fn.tareas)
        case "4":
            fn.eliminar_tarea(fn.tareas)
        case "5":
            print("gracias por usar el software, Desconectando.....")
            break
        case _:
            print("opcio invalida")