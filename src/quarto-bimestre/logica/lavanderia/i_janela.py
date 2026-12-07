import tkinter as tk
class Janela():
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Lavanderia")
        self.janela.geometry("400x300")

        self.rotulo = tk.Label(self.janela)
        self.rotulo.pack(pady=20)

        self.botao = tk.Button(self.janela, text="Fechar", command=self.janela.destroy)
        self.botao.pack()

        self.janela.mainloop()
        
    def informacoes(self, informacoes):
            self.rotulo.text = informacoes

