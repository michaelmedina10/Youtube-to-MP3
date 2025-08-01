import os
import tkinter as tk
from tkinter import ttk, messagebox
from ttkbootstrap import Style
from ttkbootstrap.widgets import Entry, Button
from downloader import download_audio

# Lista de links
LINKS = []

# Cria a pasta de download
DOWNLOAD_PATH = os.path.join(os.getcwd(), "downloads")
os.makedirs(DOWNLOAD_PATH, exist_ok=True)

def adicionar_link():
    url = entrada.get().strip()
    if url:
        LINKS.append(url)
        lista_links.insert(tk.END, url)
        entrada.delete(0, tk.END)

def remover_link():
    try:
        idx = lista_links.curselection()[0]
        lista_links.delete(idx)
        del LINKS[idx]
    except IndexError:
        messagebox.showinfo("Aviso", "Selecione um link para remover.")

def baixar():
    if not LINKS:
        messagebox.showinfo("Aviso", "Nenhum link adicionado.")
        return

    for link in LINKS:
        try:
            download_audio(link, DOWNLOAD_PATH)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao baixar:\n{link}\n{e}")

    messagebox.showinfo("Concluído", "Todos os downloads foram finalizados!")

# Criação da janela principal
janela = tk.Tk()
janela.title("YouTube para MP3")
janela.geometry("600x450")
janela.resizable(False, False)

# Aplica tema moderno
style = Style("superhero")  # ou "superhero", "darkly", "cyborg", etc.

# Frame principal
frame = ttk.Frame(janela)
frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

# Entrada + botão adicionar
entrada = Entry(frame, width=55)
entrada.grid(row=0, column=0, padx=(0, 10), pady=(0, 10), sticky="w")

btn_add = Button(frame, text="Adicionar", command=adicionar_link, bootstyle="success")
btn_add.grid(row=0, column=1, pady=(0, 10), sticky="e")

# Listbox com Scrollbar
list_frame = ttk.Frame(frame)
list_frame.grid(row=1, column=0, columnspan=2, pady=10)

lista_links = tk.Listbox(list_frame, width=70, height=12)
lista_links.pack(side="left", fill="y")

scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=lista_links.yview)
scrollbar.pack(side="right", fill="y")
lista_links.config(yscrollcommand=scrollbar.set)

# Botões de ação
btn_remove = Button(frame, text="Remover Selecionado", command=remover_link, bootstyle="warning")
btn_remove.grid(row=2, column=0, sticky="w", pady=(10, 0))

btn_download = Button(frame, text="Baixar Todos", command=baixar, bootstyle="primary")
btn_download.grid(row=2, column=1, sticky="e", pady=(10, 0))

janela.mainloop()