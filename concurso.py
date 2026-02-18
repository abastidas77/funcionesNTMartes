# Crear una lista de 200 notas


#En python debo usar librerias para facilitar mi trabajo

import random

numeroAleatorio=random.randint(1,5)
print(f"el numero generado fue :{numeroAleatorio}")

notas=[]
for i in range(5):
    nota=random.randint(1,5)
    #como agrego un elemento a una lista
    notas.append(nota)



#probando los metodos de las listas (list methods)
#notas.insert(0,45)
#notas.pop(0)
#notas.sort(reverse=True)
#valor=notas.index(45)

notas.clear()
print(notas)
