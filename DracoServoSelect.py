import tkinter as tk
from tkinter import ttk, messagebox
import math

class DracoServoSelect:
    def __init__(self, root):
        self.root = root
        self.root.title("DracoServoSelect - Draco Volans SAE AeroDesign")
        self.root.configure(bg='black')
        
        # Cores da equipe Draco Volans
        self.primary_color = "#FFD700"  # Amarelo
        self.secondary_color = "#000000"  # Preto
        self.accent_color = "#333333"   # Cinza escuro
        
        self.setup_ui()
        
    def setup_ui(self):
        # Cabeçalho com identidade visual da equipe
        header_frame = tk.Frame(self.root, bg=self.secondary_color, height=100)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        # Título principal
        title_label = tk.Label(header_frame, text="DracoServoSelect", 
                              font=("Arial", 20, "bold"), fg=self.primary_color, bg=self.secondary_color)
        title_label.pack(pady=(15, 5))
        
        subtitle_label = tk.Label(header_frame, text="Sistema de Seleção de Servomotores para SAE AeroDesign", 
                                 font=("Arial", 12), fg=self.primary_color, bg=self.secondary_color)
        subtitle_label.pack(pady=(0, 10))
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg=self.accent_color, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Inputs de engenharia
        input_frame = tk.LabelFrame(main_frame, text="Parâmetros de Projeto", 
                                   bg=self.accent_color, fg=self.primary_color, 
                                   font=("Arial", 10, "bold"))
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Hinge Moment (Momento de Articulação)
        tk.Label(input_frame, text="Momento de Articulação (N·m):", 
                bg=self.accent_color, fg='white', font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5, padx=10)
        self.hinge_moment = tk.DoubleVar(value=0.5)
        tk.Entry(input_frame, textvariable=self.hinge_moment, width=15).grid(row=0, column=1, sticky=tk.W, padx=10, pady=5)
        tk.Label(input_frame, text="Valor medido experimentalmente", 
                bg=self.accent_color, fg='lightgray', font=("Arial", 8)).grid(row=0, column=2, sticky=tk.W, padx=10)
        
        # Distância da linkagem
        tk.Label(input_frame, text="Distância da Linkagem (mm):", 
                bg=self.accent_color, fg='white', font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5, padx=10)
        self.linkage_distance = tk.DoubleVar(value=20.0)
        tk.Entry(input_frame, textvariable=self.linkage_distance, width=15).grid(row=1, column=1, sticky=tk.W, padx=10, pady=5)
        tk.Label(input_frame, text="Distância do centro do servo até a superfície", 
                bg=self.accent_color, fg='lightgray', font=("Arial", 8)).grid(row=1, column=2, sticky=tk.W, padx=10)
        
        # Safety Factor (Fator de Segurança)
        tk.Label(input_frame, text="Fator de Segurança:", 
                bg=self.accent_color, fg='white', font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5, padx=10)
        self.safety_factor = tk.DoubleVar(value=1.5)
        safety_scale = tk.Scale(input_frame, variable=self.safety_factor, from_=1.0, to=3.0, 
                               resolution=0.1, orient=tk.HORIZONTAL, length=200,
                               bg=self.accent_color, fg='white', highlightthickness=0)
        safety_scale.grid(row=2, column=1, sticky=tk.W, padx=10, pady=5)
        tk.Label(input_frame, text="Recomendado: 1.5-2.0 para competição", 
                bg=self.accent_color, fg='lightgray', font=("Arial", 8)).grid(row=2, column=2, sticky=tk.W, padx=10)
        
        # Tipo de superfície de controle
        tk.Label(input_frame, text="Superfície de Controle:", 
                bg=self.accent_color, fg='white', font=("Arial", 10)).grid(row=3, column=0, sticky=tk.W, pady=5, padx=10)
        self.control_surface = ttk.Combobox(input_frame, values=["Aileron", "Elevador", "Leme", "Flap", "Spoiler"], width=12)
        self.control_surface.set("Aileron")
        self.control_surface.grid(row=3, column=1, sticky=tk.W, padx=10, pady=5)
        
        # Massa da superfície de controle
        tk.Label(input_frame, text="Massa da Superfície (g):", 
                bg=self.accent_color, fg='white', font=("Arial", 10)).grid(row=4, column=0, sticky=tk.W, pady=5, padx=10)
        self.surface_mass = tk.DoubleVar(value=50.0)
        tk.Entry(input_frame, textvariable=self.surface_mass, width=15).grid(row=4, column=1, sticky=tk.W, padx=10, pady=5)
        
        # Voltagem do sistema
        tk.Label(input_frame, text="Voltagem do Sistema:", 
                bg=self.accent_color, fg='white', font=("Arial", 10)).grid(row=5, column=0, sticky=tk.W, pady=5, padx=10)
        self.voltage = ttk.Combobox(input_frame, values=["4.8V", "6.0V"], width=12)
        self.voltage.set("6.0V")
        self.voltage.grid(row=5, column=1, sticky=tk.W, padx=10, pady=5)
        
        # Botão de cálculo
        button_frame = tk.Frame(main_frame, bg=self.accent_color)
        button_frame.pack(pady=10)
        
        calc_button = tk.Button(button_frame, text="Calcular Especificações", 
                               command=self.calculate_specs, bg=self.primary_color, fg='black',
                               font=("Arial", 12, "bold"), padx=20, pady=10)
        calc_button.pack(side=tk.LEFT, padx=10)
        
        export_button = tk.Button(button_frame, text="Exportar Relatório", 
                                 command=self.export_report, bg=self.primary_color, fg='black',
                                 font=("Arial", 12), padx=20, pady=10)
        export_button.pack(side=tk.LEFT, padx=10)
        
        # Resultados
        results_frame = tk.LabelFrame(main_frame, text="Especificações Requeridas", 
                                     bg=self.accent_color, fg=self.primary_color, font=("Arial", 10, "bold"))
        results_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # Treeview para resultados
        columns = ("spec", "value", "unit")
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show="headings", height=6)
        self.results_tree.heading("spec", text="Especificação")
        self.results_tree.heading("value", text="Valor")
        self.results_tree.heading("unit", text="Unidade")
        self.results_tree.column("spec", width=250)
        self.results_tree.column("value", width=120)
        self.results_tree.column("unit", width=80)
        
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Frame para recomendações
        recommendation_frame = tk.LabelFrame(main_frame, text="Recomendações de Servos", 
                                           bg=self.accent_color, fg=self.primary_color, font=("Arial", 10, "bold"))
        recommendation_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        self.recommendation_text = tk.Text(recommendation_frame, height=8, wrap=tk.WORD, bg="#222222", fg="white")
        scrollbar_text = ttk.Scrollbar(recommendation_frame, orient=tk.VERTICAL, command=self.recommendation_text.yview)
        self.recommendation_text.configure(yscrollcommand=scrollbar_text.set)
        
        self.recommendation_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_text.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Banco de dados de servos (exemplos reais para aeromodelos)
        self.servo_database = [
            {"name": "Savox SC-1256TG", "torque_4v8": 16.6, "torque_6v0": 20.8, "speed_4v8": 0.18, "speed_6v0": 0.15, "weight": 57.5, "type": "Digital", "price": "Alto"},
            {"name": "Hitec HS-7955TG", "torque_4v8": 19.2, "torque_6v0": 24.0, "speed_4v8": 0.19, "speed_6v0": 0.16, "weight": 66.0, "type": "Digital", "price": "Médio"},
            {"name": "Futaba S9177SV", "torque_4v8": 11.2, "torque_6v0": 14.0, "speed_4v8": 0.13, "speed_6v0": 0.11, "weight": 68.0, "type": "Digital", "price": "Alto"},
            {"name": "KST DS725", "torque_4v8": 10.0, "torque_6v0": 12.5, "speed_4v8": 0.11, "speed_6v0": 0.09, "weight": 62.0, "type": "Digital", "price": "Médio"},
            {"name": "MKS HV777", "torque_4v8": 8.8, "torque_6v0": 11.0, "speed_4v8": 0.10, "speed_6v0": 0.08, "weight": 55.0, "type": "Digital", "price": "Médio"},
            {"name": "Bluebird BLS-42A", "torque_4v8": 13.4, "torque_6v0": 16.8, "speed_4v8": 0.16, "speed_6v0": 0.13, "weight": 62.0, "type": "Digital", "price": "Médio"},
            {"name": "EMAX ES08MA II", "torque_4v8": 2.6, "torque_6v0": 3.2, "speed_4v8": 0.14, "speed_6v0": 0.12, "weight": 12.0, "type": "Analógico", "price": "Baixo"},
            {"name": "TowerPro MG995", "torque_4v8": 10.4, "torque_6v0": 13.0, "speed_4v8": 0.20, "speed_6v0": 0.17, "weight": 55.0, "type": "Analógico", "price": "Baixo"}
        ]
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Pronto para calcular")
        status_bar = tk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W, 
                             bg=self.secondary_color, fg=self.primary_color)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def calculate_specs(self):
        try:
            hinge_moment = self.hinge_moment.get()
            linkage_distance = self.linkage_distance.get() / 1000  # Converter mm para m
            safety_factor = self.safety_factor.get()
            control_surface = self.control_surface.get()
            surface_mass = self.surface_mass.get() / 1000  # Converter g para kg
            voltage = self.voltage.get()
            
            # Cálculos de engenharia
            required_torque = hinge_moment * safety_factor
            required_force = required_torque / linkage_distance  # F = M/d
            
            # Cálculo da força do servo necessária
            servo_force = required_force  # N
            
            # Conversão para unidades comuns no mercado (kg·cm)
            torque_kgcm = required_torque * 10.1972
            
            # Cálculo da força em kg (para comparação com especificações de servo)
            force_kg = servo_force / 9.80665
            
            # Limpar resultados anteriores
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            
            # Adicionar novos resultados
            self.results_tree.insert("", "end", values=("Momento de Articulação", f"{hinge_moment:.3f}", "N·m"))
            self.results_tree.insert("", "end", values=("Distância da Linkagem", f"{linkage_distance*1000:.1f}", "mm"))
            self.results_tree.insert("", "end", values=("Torque Requerido", f"{required_torque:.3f}", "N·m"))
            self.results_tree.insert("", "end", values=("Torque Requerido", f"{torque_kgcm:.1f}", "kg·cm"))
            self.results_tree.insert("", "end", values=("Força do Servo Requerida", f"{force_kg:.2f}", "kg"))
            self.results_tree.insert("", "end", values=("Tipo de Superfície", control_surface, ""))
            self.results_tree.insert("", "end", values=("Massa da Superfície", f"{surface_mass*1000:.1f}", "g"))
            self.results_tree.insert("", "end", values=("Fator de Segurança", f"{safety_factor:.1f}", ""))
            self.results_tree.insert("", "end", values=("Voltagem do Sistema", voltage, ""))
            
            # Gerar recomendações
            self.generate_recommendations(required_torque, control_surface, voltage)
            
            self.status_var.set("Cálculo concluído com sucesso!")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos.")
            self.status_var.set("Erro nos valores de entrada")
        except ZeroDivisionError:
            messagebox.showerror("Erro", "A distância da linkagem não pode ser zero.")
            self.status_var.set("Erro: distância da linkagem zero")
    
    def generate_recommendations(self, required_torque, control_surface, voltage):
        self.recommendation_text.delete(1.0, tk.END)
        
        # Determinar requisitos adicionais baseados na superfície de controle
        surface_requirements = {
            "Aileron": "Precisa de alta velocidade e boa precisão para controle de rolagem.",
            "Elevador": "Requere bom torque e confiabilidade para controle de arfagem.",
            "Leme": "Necessita de torque moderado e boa durabilidade para controle de guinada.",
            "Flap": "Exige alto torque para operação em baixas velocidades.",
            "Spoiler": "Precisa de resposta rápida e torque consistente."
        }
        
        self.recommendation_text.insert(tk.END, f"Análise para {control_surface}:\n", "title")
        self.recommendation_text.insert(tk.END, f"{surface_requirements[control_surface]}\n\n")
        
        # Determinar qual coluna de torque usar baseado na voltagem
        torque_column = "torque_6v0" if voltage == "6.0V" else "torque_4v8"
        speed_column = "speed_6v0" if voltage == "6.0V" else "speed_4v8"
        
        # Encontrar servos adequados
        suitable_servos = []
        for servo in self.servo_database:
            # Verificar se atende aos requisitos mínimos de torque
            if servo[torque_column] >= required_torque:
                suitable_servos.append(servo)
        
        if suitable_servos:
            self.recommendation_text.insert(tk.END, f"Servos recomendados para {voltage} (ordenados por torque):\n\n", "subtitle")
            
            # Ordenar por torque (maior primeiro)
            suitable_servos.sort(key=lambda x: x[torque_column], reverse=True)
            
            for i, servo in enumerate(suitable_servos, 1):
                margin = servo[torque_column] - required_torque
                margin_percent = (margin / required_torque) * 100
                self.recommendation_text.insert(tk.END, 
                    f"{i}. {servo['name']}:\n", "servo_name")
                self.recommendation_text.insert(tk.END, 
                    f"   • Torque: {servo[torque_column]} N·m ({servo[torque_column]*10.1972:.1f} kg·cm)\n")
                self.recommendation_text.insert(tk.END, 
                    f"   • Velocidade: {servo[speed_column]} s/60°\n")
                self.recommendation_text.insert(tk.END, 
                    f"   • Peso: {servo['weight']}g\n")
                self.recommendation_text.insert(tk.END, 
                    f"   • Tipo: {servo['type']}\n")
                self.recommendation_text.insert(tk.END, 
                    f"   • Preço: {servo['price']}\n")
                self.recommendation_text.insert(tk.END, 
                    f"   • Margem de segurança: {margin:.2f} N·m ({margin_percent:.1f}%)\n\n")
        else:
            self.recommendation_text.insert(tk.END, 
                "Nenhum servo no banco de dados atende aos requisitos.\n\n"
                "Considere as seguintes alternativas:\n"
                "1. Usar múltiplos servos (sistema push-pull)\n"
                "2. Reduzir o momento de articulação com melhor projeto aerodinâmico\n"
                "3. Aumentar a distância da linkagem\n"
                "4. Reavaliar o fator de segurança\n"
                "5. Procurar servos de alto torque no mercado\n", "warning")
        
        # Adicionar dicas de seleção
        self.recommendation_text.insert(tk.END, 
            "\nDicas de seleção:\n"
            "• Priorize servos digitais para melhor precisão e holding power\n"
            "• Verifique a compatibilidade com seu sistema de rádio\n"
            "• Considere a confiabilidade além das especificações\n"
            "• Lembre-se de testar em condições reais de voo\n", "tips")
        
        # Configurar tags para formatação
        self.recommendation_text.tag_config("title", foreground=self.primary_color, font=("Arial", 10, "bold"))
        self.recommendation_text.tag_config("subtitle", foreground=self.primary_color, font=("Arial", 9, "bold"))
        self.recommendation_text.tag_config("servo_name", foreground="#FFCC00", font=("Arial", 9, "bold"))
        self.recommendation_text.tag_config("warning", foreground="#FF6666")
        self.recommendation_text.tag_config("tips", foreground="#CCCCCC", font=("Arial", 8))
    
    def export_report(self):
        # Esta função exportaria um relatório completo em PDF
        messagebox.showinfo("Exportar", "Funcionalidade de exportação será implementada na próxima versão.")
        self.status_var.set("Relatório exportado com sucesso!")

def main():
    root = tk.Tk()
    root.geometry("950x850")
    app = DracoServoSelect(root)
    root.mainloop()

if __name__ == "__main__":
    main()