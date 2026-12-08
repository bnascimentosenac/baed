"""
BAED - Fila de roteadores/switches
Interface gráfica (Tkinter) para o Roteadores.py

Reaproveita as classes Pacote, FilaDePorta e Roteador sem alterá-las.
As mensagens que elas imprimem no console são capturadas e mostradas
na área de log da janela.
"""

import io
import tkinter as tk
from contextlib import redirect_stdout
from tkinter import messagebox, ttk

from Roteadores import Pacote, Roteador

PORTAS_PADRAO = ["eth0", "eth1", "eth2"]


class JanelaFilaRoteadores(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BAED - Fila de Roteadores/Switches")
        self.resizable(False, False)

        self.roteador = None
        self.proximo_id = 1

        self._montar_topo()
        self._montar_envio()
        self._montar_acoes()
        self._montar_tabela()
        self._montar_log()

        self.criar_roteador()

    # ---------- montagem da interface ----------

    def _montar_topo(self):
        frame = ttk.LabelFrame(self, text="Roteador")
        frame.pack(fill="x", padx=10, pady=(10, 5))

        ttk.Label(frame, text="Capacidade do buffer por porta:").grid(row=0, column=0, padx=6, pady=6)
        self.spin_capacidade = ttk.Spinbox(frame, from_=1, to=20, width=5)
        self.spin_capacidade.set(3)
        self.spin_capacidade.grid(row=0, column=1, padx=6, pady=6)

        ttk.Button(frame, text="Criar / reiniciar roteador", command=self.criar_roteador).grid(
            row=0, column=2, padx=10, pady=6
        )

    def _montar_envio(self):
        frame = ttk.LabelFrame(self, text="Enviar pacote")
        frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame, text="Origem:").grid(row=0, column=0, padx=6, pady=6, sticky="e")
        self.campo_origem = ttk.Entry(frame, width=16)
        self.campo_origem.grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(frame, text="Destino:").grid(row=0, column=2, padx=6, pady=6, sticky="e")
        self.campo_destino = ttk.Entry(frame, width=16)
        self.campo_destino.grid(row=0, column=3, padx=6, pady=6)

        ttk.Label(frame, text="Tamanho (bytes):").grid(row=1, column=0, padx=6, pady=6, sticky="e")
        self.campo_tamanho = ttk.Entry(frame, width=16)
        self.campo_tamanho.insert(0, "512")
        self.campo_tamanho.grid(row=1, column=1, padx=6, pady=6)

        ttk.Label(frame, text="Porta de saída:").grid(row=1, column=2, padx=6, pady=6, sticky="e")
        self.combo_porta = ttk.Combobox(frame, values=PORTAS_PADRAO, width=13, state="readonly")
        self.combo_porta.current(0)
        self.combo_porta.grid(row=1, column=3, padx=6, pady=6)

        ttk.Button(frame, text="Enviar pacote", command=self.enviar_pacote).grid(
            row=0, column=4, rowspan=2, padx=10, pady=6
        )

    def _montar_acoes(self):
        frame = ttk.Frame(self)
        frame.pack(fill="x", padx=10, pady=5)

        ttk.Button(frame, text="Transmitir um ciclo (round-robin)", command=self.transmitir_ciclo).pack(
            side="left", padx=4
        )
        ttk.Button(frame, text="Ver relatório", command=self.atualizar_log_relatorio).pack(side="left", padx=4)
        ttk.Button(frame, text="Limpar log", command=self.limpar_log).pack(side="left", padx=4)

        frame_descarte = ttk.LabelFrame(self, text="Descartar pacote ainda na fila (cancelamento)")
        frame_descarte.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_descarte, text="ID do pacote:").grid(row=0, column=0, padx=6, pady=6, sticky="e")
        self.campo_id_descarte = ttk.Entry(frame_descarte, width=10)
        self.campo_id_descarte.grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(frame_descarte, text="Porta:").grid(row=0, column=2, padx=6, pady=6, sticky="e")
        self.combo_porta_descarte = ttk.Combobox(
            frame_descarte, values=PORTAS_PADRAO, width=13, state="readonly"
        )
        self.combo_porta_descarte.current(0)
        self.combo_porta_descarte.grid(row=0, column=3, padx=6, pady=6)

        ttk.Button(frame_descarte, text="Descartar pacote", command=self.descartar_pacote).grid(
            row=0, column=4, padx=10, pady=6
        )

    def _montar_tabela(self):
        frame = ttk.LabelFrame(self, text="Status das portas")
        frame.pack(fill="x", padx=10, pady=5)

        colunas = ("porta", "na_fila", "transmitidos", "descartados")
        self.tabela = ttk.Treeview(frame, columns=colunas, show="headings", height=len(PORTAS_PADRAO))
        for coluna, titulo in zip(colunas, ("Porta", "Na fila", "Transmitidos", "Descartados")):
            self.tabela.heading(coluna, text=titulo)
            self.tabela.column(coluna, width=110, anchor="center")
        self.tabela.pack(padx=6, pady=6)

    def _montar_log(self):
        frame = ttk.LabelFrame(self, text="Log")
        frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        self.texto_log = tk.Text(frame, width=78, height=14, state="disabled", wrap="word")
        self.texto_log.pack(padx=6, pady=6, fill="both", expand=True)

    # ---------- ações ----------

    def criar_roteador(self):
        try:
            capacidade = int(self.spin_capacidade.get())
        except ValueError:
            capacidade = 3
        self.roteador = Roteador("R1", PORTAS_PADRAO, capacidade_por_porta=capacidade)
        self.proximo_id = 1
        self.limpar_log()
        self._escrever_log(f"Roteador criado com capacidade {capacidade} por porta.\n")
        self.atualizar_tabela()

    def enviar_pacote(self):
        origem = self.campo_origem.get().strip()
        destino = self.campo_destino.get().strip()
        porta = self.combo_porta.get()

        if not origem or not destino:
            messagebox.showwarning("Dados incompletos", "Preencha origem e destino.")
            return
        try:
            tamanho = int(self.campo_tamanho.get().strip())
        except ValueError:
            messagebox.showwarning("Tamanho inválido", "O tamanho precisa ser um número inteiro.")
            return

        # ID automático, guardado como texto ("1", "2", "3"...)
        nome = str(self.proximo_id)
        pacote = Pacote(nome, origem, destino, tamanho)
        self.proximo_id += 1

        saida = io.StringIO()
        with redirect_stdout(saida):
            self.roteador.encaminhar(pacote, porta)
        self._escrever_log(saida.getvalue())
        self.atualizar_tabela()

    def descartar_pacote(self):
        id_pacote = self.campo_id_descarte.get().strip()
        if not id_pacote:
            messagebox.showwarning("ID inválido", "Digite o ID do pacote.")
            return
        porta = self.combo_porta_descarte.get()

        saida = io.StringIO()
        with redirect_stdout(saida):
            self.roteador.descartar(id_pacote, porta)
        self._escrever_log(saida.getvalue())
        self.atualizar_tabela()

    def transmitir_ciclo(self):
        saida = io.StringIO()
        with redirect_stdout(saida):
            self.roteador.transmitir_ciclo()
        texto = saida.getvalue() or "(nenhuma porta tinha pacote para transmitir)\n"
        self._escrever_log(texto)
        self.atualizar_tabela()

    def atualizar_log_relatorio(self):
        saida = io.StringIO()
        with redirect_stdout(saida):
            self.roteador.relatorio()
        self._escrever_log(saida.getvalue())
        self.atualizar_tabela()

    def atualizar_tabela(self):
        self.tabela.delete(*self.tabela.get_children())
        for porta, fila in self.roteador.portas.items():
            self.tabela.insert(
                "", "end",
                values=(porta, fila.tamanho(), fila.pacotes_processados, fila.pacotes_descartados),
            )

    def limpar_log(self):
        self.texto_log.configure(state="normal")
        self.texto_log.delete("1.0", "end")
        self.texto_log.configure(state="disabled")

    def _escrever_log(self, texto):
        self.texto_log.configure(state="normal")
        self.texto_log.insert("end", texto)
        self.texto_log.see("end")
        self.texto_log.configure(state="disabled")


if __name__ == "__main__":
    app = JanelaFilaRoteadores()
    app.mainloop()