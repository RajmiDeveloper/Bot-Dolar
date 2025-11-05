import csv
import os
from collections import deque

struct_line = {
    "date",
    "mepof",
    "ofmep",
}
own_rute = os.path.dirname(os.path.abspath(__file__))
def last_line():
    log_file = './log.csv'
    log_file = os.path.join(own_rute, log_file)

    try:
        with open(log_file, 'r', encoding='utf-8') as f:
            lector = csv.reader(f)
            q = deque(lector, maxlen=1)
        if q:
            ultima_linea = q[0]
            return ultima_linea
        else:
            print("El archivo está vacío.")

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{log_file}'")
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