# Tenía una confusión muy grande de por qué en def agregar_tarea(lista)
# el nombre entre paréntesis era "lista" y no "tareas".
# 
# Ahora entendí que la función def agregar_tarea(lista) debe servir para
# cualquier lista que esté por fuera de la función, como en este caso "tareas".
#
# El nombre "lista" es solo un nombre temporal que existe dentro de la función.
# Luego, cuando llamo la función desde app.py (por ejemplo fn.agregar_tarea(fn.tareas)),
# decido a qué lista real se le aplican los cambios.
#
# Si yo llamara la función def agregar_tarea(tareas), no estaría mal,
# pero haría parecer que la función solo sirve para esa lista específica "tareas",
# y no para otras posibles listas.
#
# Por eso se usa un nombre genérico como "lista", para poder reutilizar
# la función con cualquier lista si el programa crece.

#El nombre dentro de la función es solo un alias temporal.
#La lista real se decide cuando llamas la función.


# lista de tareas
tareas = []

# funciones del programa

def agregar_tarea(lista): # a este parametro de funciones "lista" es temporal, porque cuando llamemos a la funcion le pasaremos la lista "tareas"
    tarea = input("agrega una tarea: ") 
    
    lista.append(tarea)
    
    print("\nla tarea a sido agregada\n")
    
    print(f"la tarea añadida fue: {tarea}.\n")
    
    print(f"la tarea se encuentra en la posicion {len(lista)}\n")
    
def ver_tareas(lista):
    
    if lista: # esto asi ya dice que si lista es = a True entonces haga tal si no se va al else   
        for indice, tarea in enumerate(lista): # la funcion enumerate() lo que hace es darle indice de posicion a los elementos de una lista, produce un objeto iterador, por eso se usa un for
            print(f"{indice + 1}. {tarea}\n")# se usa un doble iterador, ya que enumerate() da el indice y luego la tarea, y asi mostramos ambos, se le agrega +1 al indice para que inicie en 1 y no en 0
    else:
        print("No hay tareas pendientes\n")
    
    print("---FIN DEL LISTADO----")

def tarea_completada(lista):
    ver_tareas(lista)# el usuario primero debe ver que tareas hay para saber cual marcar como completada
    
    completada = int(input("\ncoloca el indice de la tarea para marcarla como completada: ")) # debe ser int, ya que luego va comparar con numeros reales si es mayor a 0 y menor a len(lista)
    if completada > 0 and completada <= len(lista): #si el numero es mayor a 0 que siempre lo sera y si ademas es menor o igual a la longitud de la lista, entoces has esto
        
        if "(completada)" in lista[completada -1]: # si la posicion que marca el usuario "completada", tiene literalmente el string "(completada)" entonces la tarea ya esta completada. "(completada)" es una marca personal para saber que una tarea esta completada
            print("\nla tarea ya estaba marcada como completada")
        else:
            lista[completada - 1] = "(completada)" + lista[completada - 1] #la posicion de la lista indicada por el usuario se reasignara por "(completada)" + la misma posicion que se esta intentando reasignar
            print("\nse marco la tarea como completada")
    
    else:
        print("\nLa opcion elegida es invalida")    
        
        
def eliminar_tarea(lista):
    espacio = bool(lista) # yo coloque esto para saber si la lista estaba vacia o no.
    
    if espacio: # pero en python basta con esto, sin lo de arriba, ya que si lista es True, tiene algo, pero lo dejo asi porque fue como yo lo hice.
        ver_tareas(lista)# pero la mejor manera es eliminar "espacio = bool(lista)" y en el if cambiar espacio por lista, que es el nombre de la lista y listo.
        
        eliminar = int(input("\ncoloca el indice de la tarea que quieras eliminar: "))
        
        if eliminar > 0 and eliminar <= len(lista):
            lista.pop(eliminar - 1) # pop elimina y lo que esta entre () es la posicion de la tarea dada por el usuario
            print("\nla tarea ha sido eliminada")
        else:
            print("\nopcion invalida")
    else: 
        print("la lista esta vacia, no se puede eliminar nada")