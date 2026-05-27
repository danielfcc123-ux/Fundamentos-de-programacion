# Curso: Fundamentos de Programación 
# Problema 5: Gestión de Horas de Equipo 

def calcular_y_clasificar(horas_diarias):
    """
    Módulo para calcular la suma total de horas y clasificar la jornada
    """
    total_horas = sum(horas_diarias) 
    
    # Lógica de Negocio [cite: 61]
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar" 
        
    return total_horas, clasificacion

def main():
    # Requisito: Matriz con 4 recursos 
    equipo_matriz = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    print("--- Registro de Horas del Equipo ---")
    
    # Llenado de la matriz mediante entrada de usuario
    for i in range(4):
        print(f"\nDatos del recurso {i+1}:")
        nombre = input("Ingrese el nombre del trabajador: ")
        
        horas_recurso = []
        for dia in dias:
            while True:
                try:
                    h = float(input(f"  Horas trabajadas el {dia}: "))
                    horas_recurso.append(h)
                    break
                except ValueError:
                    print("  Error: Ingrese un valor numérico válido.")
        
        # Guardar en la matriz: [Nombre, Lun, Mar, Mie, Jue, Vie] 
        equipo_matriz.append([nombre] + horas_recurso)

    # Procesamiento y Salida 
    print("\n" + "="*55)
    print(f"{'RECURSO':<20} | {'TOTAL HORAS':<12} | {'CLASIFICACIÓN'}")
    print("-" * 55)
    
    for fila in equipo_matriz:
        nombre_empleado = fila[0]
        # Extraer solo los valores numéricos de las horas
        solo_horas = fila[1:]
        
        # Uso del módulo requerido 
        total, jornada = calcular_y_clasificar(solo_horas)
        
        print(f"{nombre_empleado:<20} | {total:<12.1f} | {jornada}")
    print("="*55)

if __name__ == "__main__":
    main()
