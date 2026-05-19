from tkinter import Button, END, Frame, Label, Scrollbar, Text, Tk, ttk

from defs import (
    carregar_json,
    formatar_data,
    gerar_dados_bloqueio,
    listar_condominios,
)


dados = carregar_json("condominios.json")
dados_feriado = carregar_json("feriados.json")
lista_condominios = listar_condominios(dados)


FONTE_TITULO = ("Arial", 20, "bold")
FONTE_SUBTITULO = ("Arial", 11)
FONTE_TEXTO = ("Arial", 12)

COR_FUNDO = "#f8fafc"
COR_PAINEL = "#ffffff"
COR_TEXTO = "#334155"
COR_TEXTO_SUAVE = "#64748b"
COR_DESTAQUE = "#3b82f6"
COR_DESTAQUE_ATIVO = "#2563eb"
COR_BORDA = "#e2e8f0"


def montar_texto_condominio(selecionado):
    bloqueio = gerar_dados_bloqueio(dados, dados_feriado, selecionado)

    texto = f"""
🏢 CONDOMÍNIO: {bloqueio['nome']}

📍 CIDADE: {bloqueio['cidade']}
"""

    if bloqueio["vesperas"]:
        texto += "\n📅 VÉSPERAS:\n"

        for vespera in bloqueio["vesperas"]:
            texto += f"\n- {vespera}"

    if bloqueio["feriados"]:
        texto += """
📅 FERIADOS:
"""

        for feriado in bloqueio["feriados"]:
            texto += f"\n- {formatar_data(feriado)}"

    texto += "\n\n🚫 DIAS PROIBIDOS:\n"

    for dia in bloqueio["dias_proibidos"]:
        texto += f"\n- {dia}"

    return texto


def main():
    janela = Tk()
    janela.title("AUXILIAR DE BLOQUEIO")
    janela.state("zoomed")
    janela.configure(bg=COR_FUNDO)
    janela.columnconfigure(0, weight=1)
    janela.rowconfigure(0, weight=1)

    estilo = ttk.Style()
    estilo.theme_use("clam")
    estilo.configure(
        "TCombobox",
        fieldbackground=COR_PAINEL,
        background=COR_PAINEL,
        foreground=COR_TEXTO,
        padding=6,
    )

    container = Frame(janela, bg=COR_FUNDO)
    container.grid(column=0, row=0, sticky="nsew")
    container.columnconfigure(0, weight=1)
    container.rowconfigure(2, weight=1)

    frame_topo = Frame(container, bg=COR_FUNDO)
    frame_topo.grid(column=0, row=0, padx=40, pady=(35, 25), sticky="ew")
    frame_topo.columnconfigure(0, weight=1)

    frame_selecao = Frame(container, bg=COR_FUNDO)
    frame_selecao.grid(column=0, row=1, padx=40, pady=(0, 15))

    frame_resultado = Frame(container, bg=COR_PAINEL, highlightbackground=COR_BORDA, highlightthickness=1)
    frame_resultado.grid(column=0, row=2, padx=60, pady=(0, 35), sticky="nsew")
    frame_resultado.columnconfigure(0, weight=1)
    frame_resultado.rowconfigure(0, weight=1)

    texto_inicial = Label(
        frame_topo,
        text="Sistema de Reservas",
        font=FONTE_TITULO,
        bg=COR_FUNDO,
        fg=COR_DESTAQUE,
    )
    texto_inicial.grid(column=0, row=0, padx=10, pady=(0, 5))

    texto_apoio = Label(
        frame_topo,
        text="Auxiliar de bloqueio por condomínio",
        font=FONTE_SUBTITULO,
        bg=COR_FUNDO,
        fg=COR_TEXTO_SUAVE,
    )
    texto_apoio.grid(column=0, row=1, padx=10, pady=0)

    label_selecao = Label(
        frame_selecao,
        text="Selecione o condomínio:",
        font=FONTE_TEXTO,
        bg=COR_FUNDO,
        fg=COR_TEXTO,
    )
    label_selecao.grid(column=0, row=0, padx=10, pady=10, sticky="w")

    combo = ttk.Combobox(
        frame_selecao,
        values=lista_condominios,
        state="readonly",
        width=48,
    )
    combo.grid(column=1, row=0, padx=10, pady=10)

    resultado = Text(
        frame_resultado,
        width=90,
        height=28,
        font=FONTE_TEXTO,
        bg=COR_PAINEL,
        fg=COR_TEXTO,
        relief="flat",
        padx=16,
        pady=14,
        wrap="word",
    )

    barra_rolagem = Scrollbar(
        frame_resultado,
        command=resultado.yview,
    )
    resultado.config(yscrollcommand=barra_rolagem.set)
    resultado.grid(column=0, row=0, padx=(18, 0), pady=18, sticky="nsew")
    barra_rolagem.grid(column=1, row=0, padx=(0, 10), pady=20, sticky="ns")
    resultado.insert(END, "Nenhum condominio selecionado")
    resultado.config(state="disabled")

    def atualizar_resultado(texto):
        resultado.config(state="normal")
        resultado.delete("1.0", END)
        resultado.insert(END, texto)
        resultado.config(state="disabled")

    def mostrar_condominio():
        selecionado = combo.get()

        if not selecionado:
            atualizar_resultado("Selecione um condomínio primeiro.")
            return

        try:
            texto = montar_texto_condominio(selecionado)
        except ValueError as erro:
            atualizar_resultado(str(erro))
            return

        atualizar_resultado(texto)

    botao = Button(
        frame_selecao,
        text="Selecionar condomínio",
        command=mostrar_condominio,
        bg=COR_DESTAQUE,
        activebackground=COR_DESTAQUE_ATIVO,
        fg="white",
        activeforeground="white",
        font=FONTE_TEXTO,
        relief="flat",
        padx=14,
        pady=6,
        cursor="hand2",
    )
    botao.grid(column=2, row=0, padx=10, pady=10)

    janela.mainloop()


if __name__ == "__main__":
    main()
