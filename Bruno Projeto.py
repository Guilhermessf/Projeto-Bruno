from pymongo import MongoClient
from cryptography.fernet import Fernet
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

# Chave e conexão
key = Fernet.generate_key()
cipher = Fernet(key)
db = MongoClient("mongodb+srv://GCandy:GuiPiRy123@cluster0.ajjbyeu.mongodb.net/?appName=Cluster0").halloween
col = db.cofre

def add_doce():
    nome = in_nome.get()
    doce = in_doce.get()
    qtd = in_qtd.get()

    if not nome or not doce or not qtd.isdigit():
        messagebox.showwarning("Aviso", "Preencha todos os campos corretamente!")
        return

    enc = cipher.encrypt(doce.encode()).decode()
    col.insert_one({"nome": nome, "doce": enc, "qtd": int(qtd), "data": datetime.utcnow().isoformat() + "Z"})
    messagebox.showinfo("✅ Sucesso", "Item registrado com sucesso!")
    in_nome.delete(0, tk.END)
    in_doce.delete(0, tk.END)
    in_qtd.delete(0, tk.END)

def ver_enc():
    box.delete("1.0", tk.END)
    box.insert(tk.END, "🔐 Dados Criptografados:\n\n")
    for d in col.find():
        box.insert(tk.END, f"👤 {d['nome']} — 🍫 {d['doce']} — 🔢 Qtd: {d['qtd']}\n")

def ver_dec():
    box.delete("1.0", tk.END)
    box.insert(tk.END, "🔓 Dados Descriptografados:\n\n")
    for d in col.find():
        try:
            doce = cipher.decrypt(d["doce"].encode()).decode()
            box.insert(tk.END, f"👤 {d['nome']} possui {d['qtd']}x 🍫 {doce}\n")
        except:
            box.insert(tk.END, "⚠️ Erro ao descriptografar um item\n")

# Interface
app = tk.Tk()
app.title("💾 Registro de Itens")
app.geometry("600x500")
bg, fg = "#ff7b00", "#4b0082"
app.configure(bg=bg)

tk.Label(app, text="📋 Candy Bank", font=("Comic Sans MS", 20, "bold"), bg=bg, fg=fg).pack(pady=10)

frame = tk.Frame(app, bg=bg)
frame.pack(pady=10)

tk.Label(frame, text="👤 Nome:", bg=bg, fg=fg).grid(row=0, column=0)
in_nome = tk.Entry(frame); in_nome.grid(row=0, column=1)

tk.Label(frame, text="🍫 Item:", bg=bg, fg=fg).grid(row=1, column=0)
in_doce = tk.Entry(frame); in_doce.grid(row=1, column=1)

tk.Label(frame, text="🔢 Quantidade:", bg=bg, fg=fg).grid(row=2, column=0)
in_qtd = tk.Entry(frame); in_qtd.grid(row=2, column=1)

f_btn = tk.Frame(app, bg=bg)
f_btn.pack(pady=10)
tk.Button(f_btn, text="💾 Registrar", bg="#ffcf48", fg=fg, command=add_doce).grid(row=0, column=0, padx=8)
tk.Button(f_btn, text="🔐 Ver Criptografados", bg="#ffcf48", fg=fg, command=ver_enc).grid(row=0, column=1, padx=8)
tk.Button(f_btn, text="🔓 Ver Descriptografados", bg="#ffcf48", fg=fg, command=ver_dec).grid(row=0, column=2, padx=8)

box = tk.Text(app, height=15, width=70, bg="#fff4e1", fg=fg, font=("Courier New", 10))
box.pack(pady=10)

tk.Label(app, text=f"🧩 Chave atual: {key.decode()}", bg=bg, fg=fg, font=("Courier", 8)).pack()

app.mainloop()
