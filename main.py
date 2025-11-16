import os

def renombrar_archivos(directorio):
    if not os.path.isdir(directorio):
        print("La ruta no es un directorio válido.")
        return

    elementos = os.listdir(directorio)

    if not elementos:
        print("La carpeta está vacía.")
        return

    for nombre in elementos:
        ruta_original = os.path.join(directorio, nombre)

        if os.path.isfile(ruta_original):
            nombre_sin_ext, extension = os.path.splitext(nombre)
            nuevo_nombre = f"{nombre_sin_ext}_old{extension}"
            ruta_nueva = os.path.join(directorio, nuevo_nombre)

            print(f"Renombrando: {nombre} → {nuevo_nombre}")
            os.rename(ruta_original, ruta_nueva)

    print("Proceso terminado.")


import os

def renombrar_archivos_recursivo(directorio):
    if not os.path.isdir(directorio):
        print("La ruta no es un directorio válido.")
        return

    # Recorre el directorio y TODOS los subdirectorios
    for ruta_actual, subdirs, archivos in os.walk(directorio):
        print(f"\nCarpeta: {ruta_actual}")

        if not archivos:
            print("   (No hay archivos en esta carpeta)")
            continue

        for nombre in archivos:
            ruta_original = os.path.join(ruta_actual, nombre)
            nombre_sin_ext, extension = os.path.splitext(nombre)
            nuevo_nombre = f"{nombre_sin_ext}_old{extension}"
            ruta_nueva = os.path.join(ruta_actual, nuevo_nombre)

            print(f"Renombrando: {nombre} → {nuevo_nombre}")
            os.rename(ruta_original, ruta_nueva)

    print("\nProceso completado en todas las carpetas.")


# 👇 Aquí pregunta la ruta al usuario
def quitar_old(directorio):
    if not os.path.isdir(directorio):
        print("La ruta no es un directorio válido.")
        return

    elementos = os.listdir(directorio)

    if not elementos:
        print("La carpeta está vacía.")
        return

    for nombre in elementos:
        ruta_original = os.path.join(directorio, nombre)

        if os.path.isfile(ruta_original):
            # Si el archivo tiene _old antes de la extensión
            if "_old" in nombre:
                nombre_sin_ext, extension = os.path.splitext(nombre)
                # Quita solo el "_old" final, no otros posibles textos
                nuevo_nombre = nombre_sin_ext.replace("_old", "") + extension
                ruta_nueva = os.path.join(directorio, nuevo_nombre)

                print(f"Renombrando: {nombre} → {nuevo_nombre}")
                os.rename(ruta_original, ruta_nueva)

    print("Proceso terminado.")



if __name__ == "__main__":
    ruta = input("Ingresa la ruta del directorio: ").strip()
    # quitar_old(ruta)
    renombrar_archivos_recursivo(ruta)
