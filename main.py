from defs import (
    carregar_json,
    formatar_data,
    gerar_dados_bloqueio,
    listar_condominios,
    subtitulo,
    titulo,
)


def escolher_condominio(condominios):
    for numero, nome_condominio in enumerate(condominios, start=1):
        print(f"[{numero}] - {nome_condominio}")

    try:
        escolha = int(input("SELECIONE UM CONDOMÍNIO : "))
        print("=" * 40)
    except ValueError:
        print("DIGITE APENAS NÚMEROS")
        exit()

    if escolha < 1 or escolha > len(condominios):
        print("Opção não válida, tente novamente!")
        exit()

    return condominios[escolha - 1]


def main():
    dados = carregar_json("condominios.json")
    dados_feriado = carregar_json("feriados.json")
    condominios = listar_condominios(dados)

    titulo("🔴 SISTEMA DE RESERVAS")

    nome_condominio = escolher_condominio(condominios)

    try:
        bloqueio = gerar_dados_bloqueio(dados, dados_feriado, nome_condominio)
    except ValueError as erro:
        print(erro)
        exit()

    subtitulo(f"CONDOMINIO 🏢 {bloqueio['nome']}!")
    subtitulo(f"CIDADE: 📍 {bloqueio['cidade']}")
    titulo("LISTA DE DIAS A BLOQUEAR:")

    if bloqueio["vesperas"]:
        subtitulo("📅 VESPERAS:")

        for vespera in bloqueio["vesperas"]:
            print("-❌ ", vespera)

    if bloqueio["feriados"]:
        titulo("📅 FERIADOS:")

        for feriado in bloqueio["feriados"]:
            print("-❌ ", formatar_data(feriado))

    titulo("🚫 Dias proibidos:")

    for dia in bloqueio["dias_proibidos"]:
        print("-⚪ ", dia)

    print("=" * 40)


if __name__ == "__main__":
    main()
