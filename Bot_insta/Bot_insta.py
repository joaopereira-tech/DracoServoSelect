import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from PIL import Image, ImageTk
import time
import random
import threading
import os

class InstagramBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Instagram Bot - Divulgação de Projetos")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        self.root.configure(bg="#fafafa")
        
        # Cores do Instagram
        self.colors = {
            "primary": "#405DE6",       # Azul principal
            "secondary": "#5851DB",     # Azul secundário
            "accent": "#833AB4",        # Roxo
            "accent2": "#C13584",       # Rosa
            "accent3": "#E1306C",       # Rosa claro
            "accent4": "#FD1D1D",       # Vermelho
            "accent5": "#F56040",       # Laranja
            "accent6": "#F77737",       # Laranja claro
            "accent7": "#FCAF45",       # Amarelo
            "accent8": "#FFDC80",       # Amarelo claro
            "background": "#fafafa",    # Fundo
            "text": "#262626",          # Texto
            "card_bg": "#ffffff",       # Fundo do card
            "border": "#dbdbdb"         # Borda
        }
        
        # Configurar estilo
        self.setup_styles()
        
        # Variáveis de controle
        self.is_running = False
        self.bot_thread = None
        
        self.create_widgets()
        
    def setup_styles(self):
        style = ttk.Style()
        
        # Configurar tema
        style.theme_use('clam')
        
        # Configurar estilos
        style.configure('Primary.TFrame', background=self.colors['primary'])
        style.configure('Card.TFrame', background=self.colors['card_bg'], relief='raised', borderwidth=1)
        style.configure('Title.TLabel', background=self.colors['card_bg'], foreground=self.colors['text'], font=('Arial', 16, 'bold'))
        style.configure('Subtitle.TLabel', background=self.colors['card_bg'], foreground=self.colors['primary'], font=('Arial', 12, 'bold'))
        style.configure('Normal.TLabel', background=self.colors['card_bg'], foreground=self.colors['text'], font=('Arial', 10))
        style.configure('Primary.TButton', background=self.colors['primary'], foreground='white', font=('Arial', 10, 'bold'), 
                        borderwidth=1, focusthickness=3, focuscolor=self.colors['primary'])
        style.configure('Secondary.TButton', background=self.colors['accent3'], foreground='white', font=('Arial', 10, 'bold'), 
                        borderwidth=1, focusthickness=3, focuscolor=self.colors['accent3'])
        style.configure('Stop.TButton', background=self.colors['accent4'], foreground='white', font=('Arial', 10, 'bold'), 
                        borderwidth=1, focusthickness=3, focuscolor=self.colors['accent4'])
        style.configure('TCheckbutton', background=self.colors['card_bg'], foreground=self.colors['text'])
        style.configure('TEntry', fieldbackground='white', foreground=self.colors['text'])
        style.configure('TSpinbox', fieldbackground='white', foreground=self.colors['text'])
        style.configure('TNotebook', background=self.colors['background'], borderwidth=0)
        style.configure('TNotebook.Tab', background=self.colors['background'], foreground=self.colors['text'], 
                        padding=[10, 5], font=('Arial', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', self.colors['card_bg'])])
        
    def create_widgets(self):
        # Header com gradiente do Instagram
        header_frame = ttk.Frame(self.root, style='Primary.TFrame', height=80)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)
        
        # Título no header
        title_label = tk.Label(header_frame, text="Instagram Bot", font=('Arial', 20, 'bold'), 
                              fg='white', bg=self.colors['primary'])
        title_label.pack(pady=20)
        
        # Notebook (abas)
        self.notebook = ttk.Notebook(self.root, style='TNotebook')
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Aba de Configuração
        self.config_frame = ttk.Frame(self.notebook, style='Card.TFrame', padding=15)
        self.notebook.add(self.config_frame, text='⚙️ Configuração')
        
        # Aba de Execução
        self.execution_frame = ttk.Frame(self.notebook, style='Card.TFrame', padding=15)
        self.notebook.add(self.execution_frame, text='🚀 Execução')
        
        # Aba de Sobre
        self.about_frame = ttk.Frame(self.notebook, style='Card.TFrame', padding=15)
        self.notebook.add(self.about_frame, text='ℹ️ Sobre')
        
        # Configuração dos widgets da aba de configuração
        self.setup_config_tab()
        
        # Configuração dos widgets da aba de execução
        self.setup_execution_tab()
        
        # Configuração dos widgets da aba de sobre
        self.setup_about_tab()
        
    def setup_config_tab(self):
        # Título
        title_label = ttk.Label(self.config_frame, text="Configuração do Instagram Bot", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))
        
        # Usuário
        user_label = ttk.Label(self.config_frame, text="Usuário:", style='Normal.TLabel')
        user_label.grid(row=1, column=0, sticky='w', pady=5)
        self.username_var = tk.StringVar()
        username_entry = ttk.Entry(self.config_frame, textvariable=self.username_var, width=30, style='TEntry')
        username_entry.grid(row=1, column=1, sticky='we', pady=5, padx=5)
        
        # Senha
        pass_label = ttk.Label(self.config_frame, text="Senha:", style='Normal.TLabel')
        pass_label.grid(row=2, column=0, sticky='w', pady=5)
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(self.config_frame, textvariable=self.password_var, width=30, show='*', style='TEntry')
        password_entry.grid(row=2, column=1, sticky='we', pady=5, padx=5)
        
        # Hashtags
        hashtags_label = ttk.Label(self.config_frame, text="Hashtags (uma por linha):", style='Normal.TLabel')
        hashtags_label.grid(row=3, column=0, sticky='nw', pady=5)
        self.hashtags_text = scrolledtext.ScrolledText(self.config_frame, width=30, height=5, 
                                                     bg='white', fg=self.colors['text'], 
                                                     font=('Arial', 9), relief='solid', borderwidth=1)
        self.hashtags_text.grid(row=3, column=1, sticky='we', pady=5, padx=5)
        self.hashtags_text.insert('1.0', "tecnologia\nprogramacao\ndesenvolvimento\ninovacao\nstartup")
        
        # Comentário
        comment_label = ttk.Label(self.config_frame, text="Comentário:", style='Normal.TLabel')
        comment_label.grid(row=4, column=0, sticky='nw', pady=5)
        self.comment_text = scrolledtext.ScrolledText(self.config_frame, width=30, height=5, 
                                                    bg='white', fg=self.colors['text'], 
                                                    font=('Arial', 9), relief='solid', borderwidth=1)
        self.comment_text.grid(row=4, column=1, sticky='we', pady=5, padx=5)
        default_comment = """🚀 Estou desenvolvendo um projeto incrível! 
É um [breve descrição do seu projeto] que ajuda [público-alvo] a [benefício].
Quer saber mais? Me chama na DM! 😊"""
        self.comment_text.insert('1.0', default_comment)
        
        # Número de posts por hashtag
        posts_label = ttk.Label(self.config_frame, text="Posts por hashtag:", style='Normal.TLabel')
        posts_label.grid(row=5, column=0, sticky='w', pady=5)
        self.posts_var = tk.IntVar(value=3)
        posts_spin = ttk.Spinbox(self.config_frame, from_=1, to=10, textvariable=self.posts_var, width=10, style='TSpinbox')
        posts_spin.grid(row=5, column=1, sticky='w', pady=5, padx=5)
        
        # Modo headless
        self.headless_var = tk.BooleanVar(value=False)
        headless_check = ttk.Checkbutton(self.config_frame, text="Modo headless (sem interface gráfica)", 
                                        variable=self.headless_var, style='TCheckbutton')
        headless_check.grid(row=6, column=0, columnspan=2, sticky='w', pady=5)
        
        # Botão de salvar configuração
        save_btn = ttk.Button(self.config_frame, text="💾 Salvar Configuração", 
                             command=self.save_config, style='Primary.TButton')
        save_btn.grid(row=7, column=0, columnspan=2, pady=10)
        
        # Configurar grid weights
        self.config_frame.columnconfigure(1, weight=1)
        for i in range(8):
            self.config_frame.rowconfigure(i, weight=0)
        
    def setup_execution_tab(self):
        # Título
        title_label = ttk.Label(self.execution_frame, text="Controle de Execução", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))
        
        # Frame de status
        status_frame = ttk.Frame(self.execution_frame, style='Card.TFrame')
        status_frame.grid(row=1, column=0, columnspan=2, sticky='we', pady=(0, 10))
        
        status_label = ttk.Label(status_frame, text="Status:", style='Subtitle.TLabel')
        status_label.grid(row=0, column=0, sticky='w', padx=5, pady=5)
        
        self.status_var = tk.StringVar(value="Pronto para iniciar")
        status_value = ttk.Label(status_frame, textvariable=self.status_var, style='Normal.TLabel')
        status_value.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        # Área de log
        log_label = ttk.Label(self.execution_frame, text="Log de Execução:", style='Subtitle.TLabel')
        log_label.grid(row=2, column=0, sticky='w', pady=(10, 5))
        
        self.log_text = scrolledtext.ScrolledText(self.execution_frame, width=70, height=20, 
                                                bg='white', fg=self.colors['text'], 
                                                font=('Consolas', 9), relief='solid', borderwidth=1)
        self.log_text.grid(row=3, column=0, columnspan=2, sticky='nsew', pady=5)
        self.log_text.config(state='disabled')
        
        # Frame de botões
        button_frame = ttk.Frame(self.execution_frame, style='Card.TFrame')
        button_frame.grid(row=4, column=0, columnspan=2, sticky='we', pady=10)
        
        self.start_btn = ttk.Button(button_frame, text="▶️ Iniciar", command=self.start_bot, style='Primary.TButton')
        self.start_btn.pack(side='left', padx=10, pady=10)
        
        self.stop_btn = ttk.Button(button_frame, text="⏹️ Parar", command=self.stop_bot, state='disabled', style='Stop.TButton')
        self.stop_btn.pack(side='right', padx=10, pady=10)
        
        # Configurar grid weights
        self.execution_frame.columnconfigure(0, weight=1)
        self.execution_frame.columnconfigure(1, weight=1)
        self.execution_frame.rowconfigure(3, weight=1)
        
    def setup_about_tab(self):
        # Título
        title_label = ttk.Label(self.about_frame, text="Sobre o Instagram Bot", style='Title.TLabel')
        title_label.pack(pady=(0, 15))
        
        # Texto sobre o aplicativo
        about_text = """
        Instagram Bot - Ferramenta de Divulgação de Projetos
        
        Esta ferramenta permite divulgar seu projeto no Instagram de forma 
        automatizada, interagindo com publicações relacionadas às hashtags 
        escolhidas.
        
        🔧 Funcionalidades:
        • Login automático no Instagram
        • Busca por hashtags relevantes
        • Interação com publicações (curtir e comentar)
        • Interface visual intuitiva
        • Log de execução em tempo real
        
        ⚠️ Importante:
        • Use com responsabilidade
        • Respeite os Termos de Serviço do Instagram
        • Não faça spam para evitar bloqueios
        • Intervalos entre ações são aleatórios para parecer mais natural
        
        Desenvolvido para fins educacionais.
        """
        
        about_label = ttk.Label(self.about_frame, text=about_text, style='Normal.TLabel', justify='left')
        about_label.pack(pady=5, padx=10, anchor='w')
        
        # Frame de informações de contato
        contact_frame = ttk.Frame(self.about_frame, style='Card.TFrame')
        contact_frame.pack(fill='x', pady=20, padx=10)
        
        contact_label = ttk.Label(contact_frame, text="📧 Contato: exemplo@email.com", style='Normal.TLabel')
        contact_label.pack(pady=10)
        
        version_label = ttk.Label(contact_frame, text="Versão: 1.0.0", style='Normal.TLabel')
        version_label.pack(pady=(0, 10))
        
    def save_config(self):
        # Validação básica
        if not self.username_var.get() or not self.password_var.get():
            messagebox.showerror("Erro", "Por favor, preencha usuário e senha.")
            return
            
        hashtags = self.hashtags_text.get('1.0', tk.END).strip().split('\n')
        if not any(hashtags):
            messagebox.showerror("Erro", "Por favor, informe pelo menos uma hashtag.")
            return
            
        messagebox.showinfo("Sucesso", "Configuração salva com sucesso!")
        
    def log_message(self, message):
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, f"{time.strftime('%H:%M:%S')} - {message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state='disabled')
        
    def start_bot(self):
        if self.is_running:
            return
            
        # Validar configuração
        if not self.username_var.get() or not self.password_var.get():
            messagebox.showerror("Erro", "Por favor, preencha usuário e senha.")
            return
            
        hashtags = [tag.strip() for tag in self.hashtags_text.get('1.0', tk.END).strip().split('\n') if tag.strip()]
        if not hashtags:
            messagebox.showerror("Erro", "Por favor, informe pelo menos uma hashtag.")
            return
            
        comment = self.comment_text.get('1.0', tk.END).strip()
        if not comment:
            messagebox.showerror("Erro", "Por favor, informe o texto do comentário.")
            return
            
        # Atualizar interface
        self.is_running = True
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.status_var.set("Executando...")
        self.log_message("Iniciando bot...")
        
        # Executar bot em thread separada
        self.bot_thread = threading.Thread(target=self.run_bot, args=(hashtags, comment), daemon=True)
        self.bot_thread.start()
        
    def stop_bot(self):
        if not self.is_running:
            return
            
        self.is_running = False
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.status_var.set("Parando...")
        self.log_message("Parando bot...")
        
    def run_bot(self, hashtags, comment_text):
        try:
            bot = InstagramBot(
                self.username_var.get(),
                self.password_var.get(),
                headless=self.headless_var.get(),
                log_callback=self.log_message
            )
            
            if not bot.login():
                self.log_message("Falha no login. Verifique usuário e senha.")
                self.stop_bot()
                return
                
            # Pequena pausa após login
            time.sleep(5)
            
            # Executa a campanha
            bot.run_campaign(
                hashtags=hashtags,
                max_posts_per_hashtag=self.posts_var.get(),
                comment_text=comment_text
            )
            
            self.log_message("Campanha concluída com sucesso!")
            self.status_var.set("Concluído")
            
        except Exception as e:
            self.log_message(f"Erro durante a execução: {str(e)}")
            self.status_var.set("Erro")
        finally:
            try:
                bot.close()
            except:
                pass
            self.stop_bot()

class InstagramBot:
    def __init__(self, username, password, headless=False, log_callback=None):
        self.username = username
        self.password = password
        self.headless = headless
        self.log_callback = log_callback if log_callback else print
        self.driver = self.setup_driver()
        
    def log(self, message):
        self.log_callback(message)
        
    def setup_driver(self):
        """Configura o driver do Chrome"""
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        if self.headless:
            chrome_options.add_argument("--headless")
        
        driver = webdriver.Chrome(options=chrome_options)
        return driver

    def login(self):
        """Faz login no Instagram"""
        try:
            self.log("Acessando Instagram...")
            self.driver.get("https://www.instagram.com/accounts/login/")
            
            # Aguarda os campos de login
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
            
            # Preenche username e password
            username_field = self.driver.find_element(By.NAME, "username")
            password_field = self.driver.find_element(By.NAME, "password")
            
            username_field.send_keys(self.username)
            password_field.send_keys(self.password)
            password_field.send_keys(Keys.RETURN)
            
            # Aguarda login completar
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Agora não') or contains(text(), 'Not Now')]"))
            )
            
            # Clica em "Agora não" para notificações
            not_now_buttons = self.driver.find_elements(By.XPATH, "//button[contains(text(), 'Agora não') or contains(text(), 'Not Now')]")
            if not_now_buttons:
                not_now_buttons[0].click()
            
            self.log("Login realizado com sucesso!")
            time.sleep(3)
            return True
            
        except Exception as e:
            self.log(f"Erro no login: {e}")
            return False

    def search_hashtag(self, hashtag):
        """Pesquisa por uma hashtag"""
        try:
            # Clica na barra de pesquisa
            search_btn = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//span[text()='Pesquisar' or text()='Search']"))
            )
            search_btn.click()
            
            # Digita a hashtag
            search_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Pesquisar' or @placeholder='Search']"))
            )
            
            search_input.clear()
            search_input.send_keys(f"#{hashtag}")
            time.sleep(2)
            
            # Seleciona a primeira opção da hashtag
            first_result = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/tags/')]"))
            )
            first_result.click()
            
            time.sleep(3)
            return True
            
        except Exception as e:
            self.log(f"Erro ao pesquisar hashtag {hashtag}: {e}")
            return False

    def interact_with_posts(self, hashtag, max_posts=10, comment_text=""):
        """Interage com posts de uma hashtag"""
        try:
            if not self.search_hashtag(hashtag):
                return
            
            # Aguarda os posts carregarem
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//article//a[contains(@href, '/p/')]"))
            )
            
            posts = self.driver.find_elements(By.XPATH, "//article//a[contains(@href, '/p/')]")
            post_urls = [post.get_attribute('href') for post in posts[:max_posts]]
            
            self.log(f"Encontrados {len(post_urls)} posts para interagir na hashtag #{hashtag}")
            
            for i, post_url in enumerate(post_urls):
                try:
                    self.log(f"Interagindo com post {i+1}/{len(post_urls)}")
                    self.driver.get(post_url)
                    
                    # Aguarda o post carregar
                    WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.XPATH, "//textarea[@placeholder='Adicione um comentário...' or @placeholder='Add a comment…']"))
                    )
                    
                    # Curtir o post
                    try:
                        like_btn = self.driver.find_element(By.XPATH, "//span[@aria-label='Curtir' or @aria-label='Like']")
                        like_btn.click()
                        self.log("Post curtido")
                        time.sleep(1)
                    except:
                        self.log("Não foi possível curtir o post")
                    
                    # Comentar no post
                    if comment_text:
                        try:
                            comment_area = self.driver.find_element(By.XPATH, "//textarea[@placeholder='Adicione um comentário...' or @placeholder='Add a comment…']")
                            comment_area.click()
                            comment_area.clear()
                            
                            # Digita o comentário gradualmente
                            for char in comment_text:
                                comment_area.send_keys(char)
                                time.sleep(random.uniform(0.05, 0.1))
                            
                            # Envia o comentário
                            comment_area.send_keys(Keys.RETURN)
                            self.log("Comentário postado")
                            time.sleep(2)
                            
                        except Exception as e:
                            self.log(f"Erro ao comentar: {e}")
                    
                    # Pausa aleatória entre interações
                    sleep_time = random.randint(5, 15)
                    self.log(f"Aguardando {sleep_time} segundos...")
                    time.sleep(sleep_time)
                    
                except Exception as e:
                    self.log(f"Erro ao interagir com post {i+1}: {e}")
                    continue
            
        except Exception as e:
            self.log(f"Erro geral na interação: {e}")

    def run_campaign(self, hashtags, max_posts_per_hashtag=5, comment_text=""):
        """Executa campanha de divulgação"""
        self.log("Iniciando campanha de divulgação...")
        
        for hashtag in hashtags:
            self.log(f"\nDivulgando na hashtag: #{hashtag}")
            self.interact_with_posts(
                hashtag=hashtag,
                max_posts=max_posts_per_hashtag,
                comment_text=comment_text
            )
            
            # Pausa maior entre hashtags
            sleep_time = random.randint(10, 20)
            self.log(f"Aguardando {sleep_time} segundos antes da próxima hashtag...")
            time.sleep(sleep_time)

    def close(self):
        """Fecha o navegador"""
        try:
            self.driver.quit()
            self.log("Navegador fechado")
        except:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    app = InstagramBotGUI(root)
    root.mainloop()