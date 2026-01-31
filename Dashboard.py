import os
import subprocess
from datetime import datetime

class GestorProyectosPOO:
    def __init__(self):
        self.ruta_base = os.path.dirname(__file__)
        self.usuario = "Mishell Alquedan"  
        self.archivo_log = os.path.join(self.ruta_base, "historial_ejecucion.txt")

    # Guardar en el historial el script que se ejecutó
    def registrar_actividad(self, script_nombre):
        fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.archivo_log, "a", encoding="utf-8") as f:
            f.write(f"[{fecha_hora}] Ejecutado: {script_nombre}\n")

    # Limpiar pantalla
    def limpiar(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    # Mostrar banner con nombre y curso
    def mostrar_banner(self):
        self.limpiar()
        print("="*50)
        print("   GESTOR DE PROYECTOS - Programación Orientada a Objetos")
        print(f"   Estudiante: {self.usuario}")  # Nombre correcto
        print("   Semana 08: Organización de Proyecto")
        print("="*50)

    # Listar carpetas de semanas
    def listar_semanas(self):
        carpetas = []
        for f in os.listdir(self.ruta_base):
            if os.path.isdir(os.path.join(self.ruta_base, f)) and not f.startswith('.'):
                carpetas.append(f)
        return sorted(carpetas)

    # Ejecutar un script Python
    def ejecutar_script(self, ruta_completa):
        try:
            print(f"\nEjecutando: {os.path.basename(ruta_completa)}...")
            self.registrar_actividad(os.path.basename(ruta_completa))
            subprocess.run(['python', ruta_completa], check=True)
            input("\nListo. Presiona Enter para continuar...")
        except:
            input("\nError al ejecutar el script. Presiona Enter para continuar...")

    # Menú principal
    def menu_principal(self):
        while True:
            self.mostrar_banner()
            semanas = self.listar_semanas()
            print("\nSECCIONES DISPONIBLES:")
            for i, semana in enumerate(semanas, 1):
                print(f"  {i}. {semana}")
            print("  L. Ver historial")
            print("  0. Salir")

            opcion = input("\nSeleccione una semana (o 0 para salir): ").lower()

            if opcion == '0':
                break
            elif opcion == 'l':
                self.ver_log()
            elif opcion.isdigit() and 1 <= int(opcion) <= len(semanas):
                self.menu_scripts(os.path.join(self.ruta_base, semanas[int(opcion)-1]))
            else:
                input("\nEntrada inválida. Presiona Enter para intentar de nuevo...")

    # Menú de scripts dentro de cada semana
    def menu_scripts(self, ruta_semana):
        while True:
            self.mostrar_banner()
            print(f"Carpeta actual: {os.path.basename(ruta_semana)}")
            scripts = [f for f in os.listdir(ruta_semana) if f.endswith('.py')]

            if not scripts:
                input("\nNo hay scripts. Enter para volver.")
                break

            for i, s in enumerate(scripts, 1):
                print(f"  {i}. {s}")
            print("  0. Volver")

            opcion = input("\nElige un script: ")
            if opcion == '0':
                break
            elif opcion.isdigit() and 1 <= int(opcion) <= len(scripts):
                self.ejecutar_script(os.path.join(ruta_semana, scripts[int(opcion)-1]))
            else:
                input("\nEntrada inválida. Presiona Enter para intentar de nuevo...")

    # Mostrar historial de scripts ejecutados
    def ver_log(self):
        self.mostrar_banner()
        print("HISTORIAL DE EJECUCIONES:")
        if os.path.exists(self.archivo_log):
            with open(self.archivo_log, "r", encoding="utf-8") as f:
                print(f.read())
        else:
            print("Sin registros.")
        input("\nPresiona Enter para volver...")

# Iniciar la aplicación
if __name__ == "__main__":
    app = GestorProyectosPOO()
    app.menu_principal()
