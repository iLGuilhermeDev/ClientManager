import tkinter as tk
from tkinter import ttk, messagebox
import database

class SistemaCadastro:
    def __init__(self, root):
        self.root = root
        self.root.title("📋 Sistema de Cadastro de Clientes")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        
        # Estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Cores
        self.cor_principal = "#2c3e50"
        self.cor_destaque = "#3498db"
        self.cor_fundo = "#ecf0f1"
        
        # Variáveis
        self.cliente_id = None
        
        # Frame principal
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        self.criar_titulo()
        
        # Formulário
        self.criar_formulario()
        
        # Botões
        self.criar_botoes()
        
        # Treeview
        self.criar_treeview()
        
        # Barra de busca
        self.criar_busca()
        
        # Carregar dados
        self.atualizar_lista()
    
    def criar_titulo(self):
        """Cria o título da aplicação"""
        titulo = tk.Label(
            self.main_frame,
            text="📋 SISTEMA DE CADASTRO DE CLIENTES",
            font=("Arial", 16, "bold"),
            bg=self.cor_principal,
            fg="white",
            pady=10
        )
        titulo.pack(fill=tk.X, pady=(0, 10))
    
    def criar_formulario(self):
        """Cria os campos do formulário"""
        frame_form = ttk.LabelFrame(self.main_frame, text="Dados do Cliente", padding=10)
        frame_form.pack(fill=tk.X, pady=(0, 10))
        
        # Configurar grid
        frame_form.columnconfigure(1, weight=1)
        frame_form.columnconfigure(3, weight=1)
        
        # Campos
        labels = ["Nome:", "Email:", "Telefone:", "Cidade:"]
        self.campos = {}
        
        for i, label in enumerate(labels):
            row = i // 2
            col = (i % 2) * 2
            
            lbl = ttk.Label(frame_form, text=label, font=("Arial", 10, "bold"))
            lbl.grid(row=row, column=col, sticky='w', padx=5, pady=5)
            
            entry = ttk.Entry(frame_form, font=("Arial", 10), width=30)
            entry.grid(row=row, column=col+1, sticky='ew', padx=5, pady=5)
            
            self.campos[label.replace(":", "")] = entry
    
    def criar_botoes(self):
        """Cria os botões de ação"""
        frame_botoes = ttk.Frame(self.main_frame)
        frame_botoes.pack(fill=tk.X, pady=5)
        
        botoes = [
            ("➕ Cadastrar", self.cadastrar, "#2ecc71"),
            ("✏️ Atualizar", self.atualizar, "#3498db"),
            ("🗑️ Deletar", self.deletar, "#e74c3c"),
            ("🔄 Limpar", self.limpar_campos, "#95a5a6"),
            ("📊 Listar Todos", self.atualizar_lista, "#f39c12")
        ]
        
        for texto, comando, cor in botoes:
            btn = tk.Button(
                frame_botoes,
                text=texto,
                command=comando,
                bg=cor,
                fg="white",
                font=("Arial", 10, "bold"),
                padx=15,
                pady=8,
                relief=tk.RAISED,
                cursor="hand2"
            )
            btn.pack(side=tk.LEFT, padx=5)
    
    def criar_busca(self):
        """Cria a barra de busca"""
        frame_busca = ttk.Frame(self.main_frame)
        frame_busca.pack(fill=tk.X, pady=5)
        
        ttk.Label(frame_busca, text="🔍 Buscar:", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.busca_entry = ttk.Entry(frame_busca, font=("Arial", 10))
        self.busca_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        btn_buscar = tk.Button(
            frame_busca,
            text="Buscar",
            command=self.buscar_clientes,
            bg=self.cor_destaque,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=5,
            cursor="hand2"
        )
        btn_buscar.pack(side=tk.LEFT, padx=5)
        
        # Bind Enter para busca
        self.busca_entry.bind('<Return>', lambda e: self.buscar_clientes())
    
    def criar_treeview(self):
        """Cria a tabela de clientes"""
        frame_tree = ttk.LabelFrame(self.main_frame, text="Lista de Clientes", padding=10)
        frame_tree.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(frame_tree)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scroll_x = ttk.Scrollbar(frame_tree, orient=tk.HORIZONTAL)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview
        colunas = ("ID", "Nome", "Email", "Telefone", "Cidade", "Data Cadastro")
        self.tree = ttk.Treeview(
            frame_tree,
            columns=colunas,
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set,
            height=10
        )
        
        # Configurar colunas
        larguras = [50, 150, 200, 120, 120, 150]
        for col, largura in zip(colunas, larguras):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=largura, anchor='w')
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)
        
        # Bind click na treeview
        self.tree.bind('<ButtonRelease-1>', self.selecionar_cliente)
    
    def cadastrar(self):
        """Cadastra um novo cliente"""
        nome = self.campos['Nome'].get().strip()
        email = self.campos['Email'].get().strip()
        telefone = self.campos['Telefone'].get().strip()
        cidade = self.campos['Cidade'].get().strip()
        
        if not nome or not email:
            messagebox.showwarning("⚠️ Atenção", "Nome e Email são obrigatórios!")
            return
        
        if '@' not in email or '.' not in email:
            messagebox.showwarning("⚠️ Atenção", "Email inválido!")
            return
        
        sucesso, mensagem = database.inserir_cliente(nome, email, telefone, cidade)
        
        if sucesso:
            messagebox.showinfo("✅ Sucesso", mensagem)
            self.limpar_campos()
            self.atualizar_lista()
        else:
            messagebox.showerror("❌ Erro", mensagem)
    
    def selecionar_cliente(self, event):
        """Preenche o formulário com os dados do cliente selecionado"""
        selecionado = self.tree.selection()
        if not selecionado:
            return
        
        item = self.tree.item(selecionado[0])
        valores = item['values']
        
        if valores:
            self.cliente_id = valores[0]
            self.campos['Nome'].delete(0, tk.END)
            self.campos['Nome'].insert(0, valores[1])
            self.campos['Email'].delete(0, tk.END)
            self.campos['Email'].insert(0, valores[2])
            self.campos['Telefone'].delete(0, tk.END)
            self.campos['Telefone'].insert(0, valores[3] if valores[3] else "")
            self.campos['Cidade'].delete(0, tk.END)
            self.campos['Cidade'].insert(0, valores[4] if valores[4] else "")
    
    def atualizar(self):
        """Atualiza os dados do cliente selecionado"""
        if not self.cliente_id:
            messagebox.showwarning("⚠️ Atenção", "Selecione um cliente para atualizar!")
            return
        
        nome = self.campos['Nome'].get().strip()
        email = self.campos['Email'].get().strip()
        telefone = self.campos['Telefone'].get().strip()
        cidade = self.campos['Cidade'].get().strip()
        
        if not nome or not email:
            messagebox.showwarning("⚠️ Atenção", "Nome e Email são obrigatórios!")
            return
        
        if '@' not in email or '.' not in email:
            messagebox.showwarning("⚠️ Atenção", "Email inválido!")
            return
        
        confirmar = messagebox.askyesno("Confirmar", f"Deseja atualizar o cliente {nome}?")
        if not confirmar:
            return
        
        sucesso, mensagem = database.atualizar_cliente(self.cliente_id, nome, email, telefone, cidade)
        
        if sucesso:
            messagebox.showinfo("✅ Sucesso", mensagem)
            self.limpar_campos()
            self.atualizar_lista()
        else:
            messagebox.showerror("❌ Erro", mensagem)
    
    def deletar(self):
        """Deleta o cliente selecionado"""
        if not self.cliente_id:
            messagebox.showwarning("⚠️ Atenção", "Selecione um cliente para deletar!")
            return
        
        nome = self.campos['Nome'].get().strip() or "Cliente"
        
        confirmar = messagebox.askyesno("Confirmar", f"Deseja realmente deletar o cliente {nome}?\n\nEsta ação não pode ser desfeita!")
        if not confirmar:
            return
        
        sucesso, mensagem = database.deletar_cliente(self.cliente_id)
        
        if sucesso:
            messagebox.showinfo("✅ Sucesso", mensagem)
            self.limpar_campos()
            self.atualizar_lista()
        else:
            messagebox.showerror("❌ Erro", mensagem)
    
    def limpar_campos(self):
        """Limpa todos os campos do formulário"""
        for entry in self.campos.values():
            entry.delete(0, tk.END)
        self.cliente_id = None
    
    def atualizar_lista(self):
        """Atualiza a treeview com todos os clientes"""
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Buscar clientes
        clientes = database.listar_clientes()
        
        # Inserir na treeview
        for cliente in clientes:
            self.tree.insert("", tk.END, values=cliente)
        
        self.limpar_campos()
    
    def buscar_clientes(self):
        """Busca clientes pelo termo digitado"""
        termo = self.busca_entry.get().strip()
        
        if not termo:
            self.atualizar_lista()
            return
        
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Buscar clientes
        clientes = database.buscar_cliente(termo)
        
        # Inserir na treeview
        for cliente in clientes:
            self.tree.insert("", tk.END, values=cliente)
        
        if not clientes:
            messagebox.showinfo("🔍 Busca", "Nenhum cliente encontrado!")

def main():
    # Criar banco de dados
    database.criar_banco()
    
    # Iniciar aplicação
    root = tk.Tk()
    app = SistemaCadastro(root)
    root.mainloop()

if __name__ == "__main__":
    main()