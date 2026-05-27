def calcular_media(notas):
    """
    Calcula a média aritmética de uma lista de notas.

    Args:
        notas (list[float]): Lista contendo as notas do estudante.

    Returns:
        float: Valor da média calculada.
    """

    media = sum(notas) / len(notas)
    return media


def verificar_aprovacao(media, media_minima=7.0):
    """
    Verifica se o estudante foi aprovado ou reprovado.

    Args:
        media (float): Média final do estudante.
        media_minima (float, optional): Média mínima para aprovação.
            O padrão é 7.0.

    Returns:
        str: 'Aprovado' ou 'Reprovado'.
    """

    if media >= media_minima:
        return "Aprovado"

    return "Reprovado"


def gerar_relatorio(alunos):
    """
    Gera um relatório completo dos estudantes.

    Args:
        alunos (list[dict]): Lista contendo os dados dos estudantes.

    Returns:
        None: Exibe o relatório diretamente no terminal.
    """

    print("=== RELATÓRIO DOS ESTUDANTES ===\n")

    for aluno in alunos:
        nome = aluno["nome"]
        notas = aluno["notas"]

        media = calcular_media(notas)
        situacao = verificar_aprovacao(media)

        print(f"Nome: {nome}")
        print(f"Notas: {notas}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {situacao}")
        print("-" * 30)
