import tkinter as tk
from tkinter import scrolledtext, messagebox
from ticket_system import TicketSystem
from usuario_thread import UsuarioThread
# --- GUI estilo menú ---
class MetroballGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Reservas Metroball")

        self.ticket_system = TicketSystem(15)
        self.ticket_system.log_callback = self.agregar_log

        tk.Label(self.root, text="--- Menu Principal ---", font=("Arial", 14)).pack(pady=5)

        self.btn1 = tk.Button(self.root, text="1. Ver sistema de tickets", width=30, command=self.opcion1)
        self.btn1.pack(pady=3)

        self.btn2 = tk.Button(self.root, text="2. Simular registro de usuarios", width=30, command=self.opcion2)
        self.btn2.pack(pady=3)

        self.btn4 = tk.Button(self.root, text="3. Salir", width=30, command=self.root.quit)
        self.btn4.pack(pady=3)

        self.log_area = scrolledtext.ScrolledText(self.root, width=50, height=20)
        self.log_area.pack(pady=5)

    def agregar_log(self, mensaje):
        self.log_area.insert(tk.END, mensaje + "\n")
        self.log_area.see(tk.END)

    def opcion1(self):
        self.ticket_system.mostrar_pistas()

    def opcion2(self):
        if None not in self.ticket_system.pistas:
            messagebox.showerror("Error", "No hay pistas disponibles. Todas están reservadas.")
            return
    
         #  se crean los hilos de usuario y se cambio la forma de inicializar los hilos para incluir el callback de log
        hilos = [UsuarioThread(i + 1, self.ticket_system, log_callback=self.agregar_log) for i in range(20)]

        for h in hilos:
            h.start()
        self.agregar_log("Todos los usuarios están intentando reservar...")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    gui = MetroballGUI()
    gui.run()
