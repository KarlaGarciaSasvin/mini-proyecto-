import threading
class TicketSystem:
    def __init__(self, total_pistas):
        self.pistas = [None] * total_pistas
        self.condition = threading.Condition()
        self.log_callback = None 



    def reservar_pista(self, usuario):
        with self.condition:
            # Verificar si hay pistas libres
            if None not in self.pistas:
                return False # No hay pistas disponibles
            idx = self.pistas.index(None)
            self.pistas[idx] = usuario
            self.condition.notify_all()
            if self.log_callback:
                self.log_callback(f"{usuario} reservó la pista {idx + 1}") 
            return True

    def mostrar_pistas(self):
        if self.log_callback:
            self.log_callback("\n--- Estado de Pistas ---")
            for i, u in enumerate(self.pistas):
                estado = u if u is not None else "Libre"
                self.log_callback(f"Pista {i+1}: {estado}")
            self.log_callback("------------------------\n")
