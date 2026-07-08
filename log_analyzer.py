NOME_ARQUIVO_LOG = "sample_log.txt"
NIVEIS_VALIDOS = ("INFO", "WARNING", "ERROR", "CRITICAL")


def ler_log(caminho_arquivo):
    eventos = []
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha:
                continue
            partes = linha.split(" ", 3)
            if len(partes) < 4:
                continue
            data, hora, nivel, mensagem = partes
            if nivel not in NIVEIS_VALIDOS:
                continue
            eventos.append({
                "data": data,
                "hora": hora,
                "nivel": nivel,
                "mensagem": mensagem,
            })
    return eventos


def contar_por_nivel(eventos):
    contagem = {nivel: 0 for nivel in NIVEIS_VALIDOS}
    for evento in eventos:
        contagem[evento["nivel"]] += 1
    return contagem


def listar_criticos(eventos):
    criticos = []
    for evento in eventos:
        if evento["nivel"] in ("ERROR", "CRITICAL"):
            criticos.append(evento)
    return criticos


def gerar_resumo(eventos):
    contagem = contar_por_nivel(eventos)
    criticos = listar_criticos(eventos)

    print("=" * 50)
    print("RESUMO DA ANALISE DE LOG")
    print("=" * 50)
    print(f"Total de eventos lidos: {len(eventos)}\n")

    print("Ocorrencias por nivel:")
    for nivel in NIVEIS_VALIDOS:
        print(f"  {nivel:<10} {contagem[nivel]}")

    print("\nEventos de ERROR / CRITICAL encontrados:")
    if criticos:
        for evento in criticos:
            print(f"  [{evento['data']} {evento['hora']}] "
                  f"{evento['nivel']}: {evento['mensagem']}")
    else:
        print("  Nenhum evento critico encontrado.")

    print("=" * 50)


eventos = ler_log(NOME_ARQUIVO_LOG)
gerar_resumo(eventos)