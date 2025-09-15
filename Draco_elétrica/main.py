import tkinter as tk
from frontend import DracoToolsGUI
from backend.backend_servo import ServoLogic
from backend.backend_fios import recommend_wire_gauge

def main():
    """
    Ponto de entrada principal da aplicação.
    Cria os backends, a interface e inicia o loop principal.
    """
    # 1. Criar as instâncias da lógica de negócio (backends)
    servo_backend = ServoLogic()
    wire_backend_func = recommend_wire_gauge

    # 2. Criar a janela principal do Tkinter
    root = tk.Tk()
    
    # 3. Criar a instância da interface (frontend), passando os backends para ela
    app = DracoToolsGUI(root, servo_logic=servo_backend, wire_logic_func=wire_backend_func)
    
    # 4. Iniciar o loop de eventos da aplicação
    root.mainloop()

if __name__ == "__main__":
    main()