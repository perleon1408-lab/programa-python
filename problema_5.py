matriz=[
    ["camilo", 8, 8, 7, 4, 2], #29
    ["isabella", 8, 6, 10, 9, 9], #42
    ["santiago", 7, 10, 9, 6, 8], #40
    ["maria", 6, 7, 8, 7, 6], #34
]
def analizar_recurso(fila):
    nombre = fila[0]       
    total = 0
    
    for i in range(1, 6): 
        total = total + fila[i]
    
    if total > 40:          
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Normal" 
    
    return nombre, total, clasificacion

for fila in matriz:
    nombre, total, clasificacion = analizar_recurso(fila)
    print(nombre, total, clasificacion)