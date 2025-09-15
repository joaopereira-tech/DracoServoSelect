import tkinter as tk
from tkinter import ttk, messagebox

class DracoToolsGUI:
    """
    Gerencia toda a interface gráfica (GUI) com abas para as diferentes ferramentas.
    Recebe as instâncias de lógica (backends) para se comunicar.
    """
    def __init__(self, root, servo_logic, wire_logic_func):
        self.root = root
        # Armazena as referências para os backends
        self.servo_logic = servo_logic
        self.wire_logic_func = wire_logic_func

        # --- Configurações da Janela e Estilo ---
        self.primary_color = "#FFD700"
        self.secondary_color = "#000000"
        self.accent_color = "#333333"
        
        self.root.title("Draco Volans - SAE AeroDesign")
        self.root.configure(bg='black')
        self.root.geometry("800x700")
        
        self._setup_main_ui()

    def _setup_main_ui(self):
        """Cria a estrutura principal da UI, incluindo o cabeçalho e as abas."""
        header_frame = tk.Frame(self.root, bg=self.secondary_color, height=80)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)
        title_label = tk.Label(header_frame, text="Draco Volans - Elétrica", font=("Arial", 20, "bold"), fg=self.primary_color, bg=self.secondary_color)
        title_label.pack(pady=20)

        # --- Estrutura de Abas ---
        style = ttk.Style()
        style.configure("TNotebook.Tab", font=("Arial", 10, "bold"), padding=[15, 5])
        
        notebook = ttk.Notebook(self.root, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        # --- Criar e Adicionar Abas ---
        servo_tab = ttk.Frame(notebook)
        wire_tab = ttk.Frame(notebook)
        notebook.add(servo_tab, text='Seleção de Servos')
        notebook.add(wire_tab, text='Calculadora de Fios')

        # Popular cada aba com seus widgets
        self._setup_servo_tab(servo_tab)
        self._setup_wire_tab(wire_tab)

    def _setup_servo_tab(self, parent_tab):
        """Cria os widgets para a aba de seleção de servos."""
        main_frame = tk.Frame(parent_tab, bg=self.accent_color, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        input_frame = tk.LabelFrame(main_frame, text="Parâmetros de Projeto", bg=self.accent_color, fg=self.primary_color, font=("Arial", 10, "bold"))
        input_frame.pack(fill=tk.X, pady=(0, 10))

        # Inputs
        tk.Label(input_frame, text="Momento de Articulação (N·m):", bg=self.accent_color, fg='white').grid(row=0, column=0, sticky=tk.W, pady=5, padx=10)
        self.servo_hinge_moment = tk.DoubleVar(value=0.5)
        tk.Entry(input_frame, textvariable=self.servo_hinge_moment, width=15).grid(row=0, column=1, sticky=tk.W)

        tk.Label(input_frame, text="Distância da Linkagem (mm):", bg=self.accent_color, fg='white').grid(row=1, column=0, sticky=tk.W, pady=5, padx=10)
        self.servo_linkage_dist = tk.DoubleVar(value=20.0)
        tk.Entry(input_frame, textvariable=self.servo_linkage_dist, width=15).grid(row=1, column=1, sticky=tk.W)

        tk.Label(input_frame, text="Fator de Segurança:", bg=self.accent_color, fg='white').grid(row=2, column=0, sticky=tk.W, pady=5, padx=10)
        self.servo_safety_factor = tk.DoubleVar(value=1.5)
        tk.Scale(input_frame, variable=self.servo_safety_factor, from_=1.0, to=3.0, resolution=0.1, orient=tk.HORIZONTAL, length=200, bg=self.accent_color, fg='white', highlightthickness=0).grid(row=2, column=1, sticky=tk.W)

        tk.Label(input_frame, text="Voltagem do Sistema:", bg=self.accent_color, fg='white').grid(row=3, column=0, sticky=tk.W, pady=5, padx=10)
        self.servo_voltage = ttk.Combobox(input_frame, values=["4.8V", "6.0V"], width=12, state="readonly")
        self.servo_voltage.set("6.0V")
        self.servo_voltage.grid(row=3, column=1, sticky=tk.W)

        # Botão
        tk.Button(main_frame, text="Calcular Servos", command=self._on_calculate_servo_click, bg=self.primary_color, fg='black', font=("Arial", 12, "bold"), padx=20, pady=10).pack(pady=15)

        # Resultados
        results_frame = tk.LabelFrame(main_frame, text="Resultados", bg=self.accent_color, fg=self.primary_color, font=("Arial", 10, "bold"))
        results_frame.pack(fill=tk.BOTH, expand=True)
        self.servo_results_text = tk.Text(results_frame, wrap=tk.WORD, bg="#222222", fg="white", font=("Courier New", 9))
        self.servo_results_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.servo_results_text.tag_config("title", foreground=self.primary_color, font=("Arial", 10, "bold", "underline"))
        self.servo_results_text.tag_config("servo_name", foreground="#FFCC00", font=("Courier New", 9, "bold"))

    def _setup_wire_tab(self, parent_tab):
        """Cria os widgets para a aba de cálculo de fios."""
        main_frame = tk.Frame(parent_tab, bg=self.accent_color, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        input_frame = tk.LabelFrame(main_frame, text="Parâmetros do Circuito", bg=self.accent_color, fg=self.primary_color, font=("Arial", 10, "bold"))
        input_frame.pack(fill=tk.X, pady=(0, 10))

        # Inputs
        tk.Label(input_frame, text="Corrente Máxima (A):", bg=self.accent_color, fg='white').grid(row=0, column=0, sticky=tk.W, pady=5, padx=10)
        self.wire_current = tk.DoubleVar(value=50.0)
        tk.Entry(input_frame, textvariable=self.wire_current, width=15).grid(row=0, column=1, sticky=tk.W)

        tk.Label(input_frame, text="Comprimento do Fio (metros):", bg=self.accent_color, fg='white').grid(row=1, column=0, sticky=tk.W, pady=5, padx=10)
        self.wire_length = tk.DoubleVar(value=0.3)
        tk.Entry(input_frame, textvariable=self.wire_length, width=15).grid(row=1, column=1, sticky=tk.W)

        tk.Label(input_frame, text="Tensão do Sistema (V):", bg=self.accent_color, fg='white').grid(row=2, column=0, sticky=tk.W, pady=5, padx=10)
        self.wire_voltage = tk.DoubleVar(value=14.8)
        tk.Entry(input_frame, textvariable=self.wire_voltage, width=15).grid(row=2, column=1, sticky=tk.W)
        
        # Botão
        tk.Button(main_frame, text="Calcular Bitola do Fio", command=self._on_calculate_wire_click, bg=self.primary_color, fg='black', font=("Arial", 12, "bold"), padx=20, pady=10).pack(pady=15)

        # Resultados
        results_frame = tk.LabelFrame(main_frame, text="Recomendação", bg=self.accent_color, fg=self.primary_color, font=("Arial", 10, "bold"))
        results_frame.pack(fill=tk.BOTH, expand=True)
        self.wire_results_text = tk.Text(results_frame, wrap=tk.WORD, bg="#222222", fg="white", font=("Courier New", 9))
        self.wire_results_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.wire_results_text.tag_config("title", foreground=self.primary_color, font=("Arial", 10, "bold", "underline"))
        self.wire_results_text.tag_config("awg", foreground="#66FF66", font=("Courier New", 14, "bold"))

    def _on_calculate_servo_click(self):
        """Pega dados da UI, chama o backend de servo e mostra os resultados."""
        try:
            reqs = self.servo_logic.calculate_requirements(
                self.servo_hinge_moment.get(), self.servo_linkage_dist.get(), self.servo_safety_factor.get()
            )
            recs = self.servo_logic.get_recommendations(reqs["required_torque_nm"], self.servo_voltage.get())

            self.servo_results_text.delete(1.0, tk.END)
            self.servo_results_text.insert(tk.END, "ESPECIFICAÇÕES MÍNIMAS\n", "title")
            self.servo_results_text.insert(tk.END, f"{'-'*40}\n")
            self.servo_results_text.insert(tk.END, f"Torque Requerido: {reqs['required_torque_nm']:.2f} N·m ({reqs['torque_kgcm']:.1f} kg·cm)\n\n")
            
            self.servo_results_text.insert(tk.END, "SERVOS RECOMENDADOS\n", "title")
            if recs:
                for servo in recs:
                    self.servo_results_text.insert(tk.END, f"- {servo['name']}:\n", "servo_name")
                    torque_col = "torque_6v0" if self.servo_voltage.get() == "6.0V" else "torque_4v8"
                    self.servo_results_text.insert(tk.END, f"  Torque: {servo[torque_col]} N·m, Peso: {servo['weight']}g, Tipo: {servo['type']}\n")
            else:
                self.servo_results_text.insert(tk.END, "Nenhum servo no banco de dados atende aos requisitos.\n")

        except Exception as e:
            messagebox.showerror("Erro no Cálculo", str(e))

    def _on_calculate_wire_click(self):
        """Pega dados da UI, chama o backend de fio e mostra os resultados."""
        try:
            result = self.wire_logic_func(
                self.wire_current.get(), self.wire_length.get(), self.wire_voltage.get()
            )

            self.wire_results_text.delete(1.0, tk.END)
            self.wire_results_text.insert(tk.END, "RESULTADO DO CÁLCULO\n", "title")
            self.wire_results_text.insert(tk.END, f"{'-'*40}\n")
            
            if result.get("error"):
                self.wire_results_text.insert(tk.END, f"Erro: {result['error']}", "awg")
            else:
                self.wire_results_text.insert(tk.END, "Bitola Mínima Recomendada:\n\n")
                self.wire_results_text.insert(tk.END, f"      {result['recommended_awg']} AWG\n\n", "awg")
                self.wire_results_text.insert(tk.END, f"Detalhes do cálculo:\n")
                self.wire_results_text.insert(tk.END, f" - Queda de Tensão: {result['voltage_drop_volts']:.2f}V ({result['voltage_drop_percent']:.1f}%)\n")
                self.wire_results_text.insert(tk.END, f" - Ampacidade Segura: {result['max_amps_supported']:.1f}A\n")

        except Exception as e:
            messagebox.showerror("Erro no Cálculo", str(e))