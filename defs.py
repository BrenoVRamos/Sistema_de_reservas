import json
from datetime import datetime, timedelta


def carregar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def titulo(texto):
    print("=" * 40)
    print(texto)
    print("=" * 40)


def subtitulo(texto):
    print(f"\n {texto}")


def formatar_data(data):
    data = datetime.strptime(data, "%Y-%m-%d")
    return data.strftime("%d/%m/%Y")


def listar_condominios(dados):
    return list(dados.keys())


def buscar_condominio(dados, nome_condominio):
    condominio = dados[nome_condominio]
    cidade = condominio["municipio"]
    return cidade, condominio


def buscar_feriados(dados_feriado, cidade):
    nacionais = dados_feriado["nacionais"]
    municipais = dados_feriado["municipais"].get(cidade)

    if municipais is None:
        raise ValueError(f"Não existem feriados cadastrados para a cidade: {cidade}")

    return sorted(set(nacionais + municipais))


def calcular_vesperas(feriados):
    vesperas = []

    for feriado in feriados:
        data = datetime.strptime(feriado, "%Y-%m-%d")
        vespera = data - timedelta(days=1)
        vesperas.append(vespera.strftime("%d/%m/%Y"))

    return vesperas


def gerar_dados_bloqueio(dados, dados_feriado, nome_condominio):
    cidade, condominio = buscar_condominio(dados, nome_condominio)
    feriados = []
    vesperas = []

    if condominio["bloquear_feriados"]:
        feriados = buscar_feriados(dados_feriado, cidade)

    if condominio["bloquear_vespera"]:
        vesperas = calcular_vesperas(feriados)

    return {
        "nome": nome_condominio,
        "cidade": cidade,
        "feriados": feriados,
        "vesperas": vesperas,
        "dias_proibidos": condominio["dias_proibidos"],
    }
