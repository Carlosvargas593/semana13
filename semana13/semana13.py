import tkinter as tk
from tkinter import messagebox


class TareaGUI(tk.Tk):
    """
    Clase principal que representa la aplicación de gestión de tareas.
    Hereda de tk. Tk para crear la ventana principal.
    """

    def __init__(self):
        super().__init__()

        # 1. Configuración de la ventana principal
        self.title("Aplicación de Tareas")
        self.geometry("400x400")
        self.configure(bg="#f2f2f2")  # Fondo gris claro

        # 2. Variables de la aplicación para almacenar los datos
        self.lista_tareas = []

        # 3. Llamada al método para construir la interfaz
        self.crear_widgets()

    def crear_widgets(self):
        """
        Método para definir y posicionar todos los componentes de la interfaz.
        """
        # Título principal de la aplicación (Label)
        titulo_label = tk.Label(self, text="📝 Mi Gestor de Tareas", font=("Arial", 16, "bold"), bg="#f2f2f2")
        titulo_label.pack(pady=10)

        # Marco para la sección de entrada de datos (Frame)
        frame_entrada = tk.Frame(self, bg="#f2f2f2")
        frame_entrada.pack(pady=5)

        # Etiqueta para el campo de texto (Label)
        label_entrada = tk.Label(frame_entrada, text="Nueva Tarea:", font=("Arial", 10), bg="#f2f2f2")
        label_entrada.pack(side=tk.LEFT, padx=5)

        # Campo de texto para que el usuario escriba (Entry)
        self.tarea_entry = tk.Entry(frame_entrada, width=35)
        self.tarea_entry.pack(side=tk.LEFT, padx=5)

        # Botón para agregar la tarea (Button)
        self.agregar_button = tk.Button(self, text="➕ Agregar Tarea", command=self.agregar_tarea, bg="#4CAF50",
                                        fg="white", relief="raised")
        self.agregar_button.pack(pady=5)

        # Separador visual
        tk.Frame(self, height=2, bg="#cccccc").pack(fill="x", padx=20, pady=5)

        # Etiqueta para la lista de tareas
        lista_label = tk.Label(self, text="Lista de Tareas Pendientes", font=("Arial", 12, "bold"), bg="#f2f2f2")
        lista_label.pack(pady=5)

        # Lista para mostrar los datos (Listbox)
        self.lista_tareas_box = tk.Listbox(self, width=50, height=10, bg="white", relief="sunken")
        self.lista_tareas_box.pack(pady=5, padx=20)

        # Botón para limpiar la lista (Button)
        self.limpiar_button = tk.Button(self, text="🧹 Limpiar Lista", command=self.limpiar_lista, bg="#f44336",
                                        fg="white", relief="raised")
        self.limpiar_button.pack(pady=10)

    def agregar_tarea(self):
        """
        Función que se activa al presionar el botón 'Agregar Tarea'.
        Obtiene el texto del campo de entrada, lo valida y lo añade a la lista.
        """
        tarea = self.tarea_entry.get().strip()  # .strip() elimina espacios en blanco al inicio y final

        if tarea:  # Verifica que el campo de texto no esté vacío
            self.lista_tareas.append(tarea)
            self.lista_tareas_box.insert(tk.END, f"- {tarea}")  # Inserta la tarea al final de la lista visual
            self.tarea_entry.delete(0, tk.END)  # Limpia el campo de entrada para el siguiente uso
        else:
            messagebox.showwarning("Advertencia", "Por favor, ingresa una tarea válida.")

    def limpiar_lista(self):
        """
        Función que se activa al presionar el botón 'Limpiar Lista'.
        Borra todos los elementos de la lista interna y de la vista.
        """
        self.lista_tareas = []  # Vacía la lista interna
        self.lista_tareas_box.delete(0, tk.END)  # Borra todos los elementos del Listbox


# Punto de entrada de la aplicación
if __name__ == "__main__":
    app = TareaGUI()
    app.mainloop()