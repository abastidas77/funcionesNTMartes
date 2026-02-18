#funcion para crear una lista de diccionarios

def crear_lista_de_diccionarios(id,documento,nombres,esBecado,cantidadEstudiantes):
    estudiantes=[]
    for i in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["esBecado"]=input("esBecado: ")
        estudiante["nombre"]=input("nombres: ")
        estudiantes.append(estudiante)
    return estudiantes    