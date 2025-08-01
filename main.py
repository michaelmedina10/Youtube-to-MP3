import os
import tkinter as tk
from tkinter import messagebox
from threading import Thread
import ttkbootstrap as ttk
from downloader import download_audio

LINKS = []
DOWNLOAD_PATH = os.path.join(os.getcwd(), "downloads")
os.makedirs(DOWNLOAD_PATH, exist_ok=True)

janela = ttk.Window(themename="darkly")
janela.title("YouTube para MP3")

status_text = tk.StringVar(value="")

def adicionar_link():
    url = entrada.get().strip()
    if url:
        LINKS.append(url)
        lista_links.insert(tk.END, url)
        entrada.delete(0, tk.END)

def remover_link():
    try:
        selecionado = lista_links.curselection()[0]
        lista_links.delete(selecionado)
        del LINKS[selecionado]
    except IndexError:
        messagebox.showinfo("Aviso", "Selecione um link para remover.")

def baixar():
    if not LINKS:
        messagebox.showinfo("Aviso", "Nenhum link adicionado.")
        return

    progress.start()
    status_text.set("⏳ Baixando...")

    try:
        for link in LINKS:
            download_audio(link, DOWNLOAD_PATH)
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao baixar {link}\n{e}")
        status_text.set("")
        progress.stop()
        return

    status_text.set("✅ Download finalizado!")
    progress.stop()

    # Limpa a lista interna e a Listbox
    LINKS.clear()
    lista_links.delete(0, tk.END)

def baixar_thread():
    Thread(target=baixar, daemon=True).start()

entrada = ttk.Entry(janela, width=50)
entrada.pack(pady=10)

btn_add = ttk.Button(janela, text="Adicionar Link", command=adicionar_link)
btn_add.pack()

lista_links = tk.Listbox(janela, width=60)
lista_links.pack(pady=10)

btn_remove = ttk.Button(janela, text="Remover Selecionado", command=remover_link)
btn_remove.pack()

btn_download = ttk.Button(janela, text="Fazer Download", command=baixar_thread)
btn_download.pack(pady=20)

label_status = ttk.Label(janela, textvariable=status_text, bootstyle="info")
label_status.pack(pady=10)

progress = ttk.Progressbar(janela, mode="indeterminate", length=200, bootstyle="info")
progress.pack(pady=10)

janela.mainloop()
