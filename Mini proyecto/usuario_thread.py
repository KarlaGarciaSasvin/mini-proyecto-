import threading
import time
import random
# --- Hilo de usuario ---
class UsuarioThread(threading.Thread):
   
    def __init__(self, id_usuario, ticket_system,log_callback=None): # se agrego el log_callback como parametro 
        super().__init__()
        self.id_usuario = id_usuario
        self.ticket_system = ticket_system
        self.log_callback = log_callback # funcion opcional para mostrar mensajes en la interfaz grafica
        # si se proporciona log_callback, los mendajes del hilo se mostraran en la interfaz



    def run(self):
        time.sleep(random.uniform(0.1, 2))
        reservado = self.ticket_system.reservar_pista(f"Usuario {self.id_usuario}")


        
        if not reservado:
            mensaje= f"[Usuario {self.id_usuario}] No pudo reservar, pistas llenas"
            if self.log_callback:
                self.log_callback(mensaje)
        else:
            print(mensaje)
