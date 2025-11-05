import csv
from collections import deque

struct_line = {
    "date",
    "mepof",
    "ofmep",
}

def last_line():
    nombre_archivo = 'log.csv'

    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as f:
            # 1. Creamos un lector de CSV
            lector = csv.reader(f)
            
            # 2. Creamos una 'deque' (cola de doble extremo) con maxlen=1
            #    Esto consume el lector y guarda SOLAMENTE el último elemento.
            q = deque(lector, maxlen=1)
        
        # 3. Comprobamos si la cola tiene algo (si el archivo no estaba vacío)
        if q:
            # q es una deque; para obtener el elemento, usamos el índice [0]
            ultima_linea = q[0]
            return ultima_linea
            # Ejemplo: ['dato_final_1', 'dato_final_2']
        else:
            print("El archivo está vacío.")

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre_archivo}'")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

def write_line(line, name):
    with open(name, 'a', newline='') as file:
        writer = csv.writer(file)
        if (isinstance(line,list)):

            writer.writerow(line)
        else:
            writer.writerow([line])

def every_line(file):
    try:
        with open(file, mode='r', encoding='utf-8', newline='') as f:
            lector_csv = csv.DictReader(f)
            todas_las_filas = list(lector_csv)
            return todas_las_filas
                    

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{file}'")
    except Exception as e:
        print(f"Ocurrió un error: {e}")