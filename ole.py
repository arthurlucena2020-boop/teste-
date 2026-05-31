from tkinter import *
from time import strftime

# Criar janela
janela = Tk()
janela.title("Relógio Digital")
janela.geometry("1080x400")
janela.resizable(False, False)

# Função para atualizar o horário
def atualizar_hora():
    horario = strftime("%H:%M:%S")
    relogio.config(text=horario)
    relogio.after(1000, atualizar_hora)

# Label do relógio
relogio = Label(
    janela,
    font=("Arial", 50, "bold"),
    background="black",
    foreground="orange",
)
relogio.pack(anchor="center", pady=150, fill="both", expand=True)

atualizar_hora()

janela.mainloop()

#Data dentro do relógio
from tkinter import *
from time import strftime

