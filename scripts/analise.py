
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def ler_relatorio(caminho):
    intervalos = []
    estatisticas = {}
    tempo = 0
    secao = None

    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()

            if linha in (
                "LOST DEADLINES",
                "COMPLETE EXECUTION",
                "KILLED"
            ):
                secao = linha
                estatisticas[secao] = {}
                continue

            tarefa = re.fullmatch(
                r"\[(.+)\] for (\d+) units - ([FLH])",
                linha
            )

            ocioso = re.fullmatch(
                r"idle for (\d+) units",
                linha
            )

            resultado = re.fullmatch(
                r"\[(.+)\] (\d+)",
                linha
            )

            if tarefa:
                nome = tarefa.group(1)
                duracao = int(tarefa.group(2))

                intervalos.append(
                    (nome, tempo, duracao)
                )

                tempo += duracao

            elif ocioso:
                duracao = int(ocioso.group(1))

                intervalos.append(
                    ("Idle", tempo, duracao)
                )

                tempo += duracao

            elif resultado and secao:
                nome = resultado.group(1)
                quantidade = int(resultado.group(2))

                estatisticas[secao][nome] = quantidade

    if not intervalos:
        raise ValueError(
            f"Relatorio sem intervalos: {caminho}"
        )

    return intervalos, estatisticas


def calcular_demanda(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        linhas = arquivo.read().splitlines()

    demanda = 0

    for linha in linhas[1:]:
        if not linha.strip():
            continue

        nome, periodo, deadline, burst = linha.split()

        demanda += int(burst) / int(periodo)

    return demanda * 100


def mostrar_estatisticas(algoritmo, intervalos, estatisticas):
    tempo_total = sum(
        duracao for _, _, duracao in intervalos
    )

    tempo_ocioso = sum(
        duracao
        for nome, _, duracao in intervalos
        if nome == "Idle"
    )

    ocupacao = (
        (tempo_total - tempo_ocioso)
        / tempo_total
    ) * 100

    print(f"\nAlgoritmo: {algoritmo}")
    print(f"Tempo total: {tempo_total}")
    print(f"Tempo ocioso: {tempo_ocioso}")
    print(f"Ocupacao da CPU: {ocupacao:.2f}%")

    for secao, tarefas in estatisticas.items():
        total = sum(tarefas.values())
        print(f"{secao}: {total}")


def gerar_grafico(resultados):
    nomes = sorted({
        nome
        for intervalos, _ in resultados.values()
        for nome, _, _ in intervalos
        if nome != "Idle"
    })

    paleta = plt.get_cmap("tab20")

    cores = {
        nome: paleta(i % 20)
        for i, nome in enumerate(nomes)
    }

    cores["Idle"] = "#D1D5DB"

    fig, ax = plt.subplots(figsize=(14, 4))

    for posicao, (algoritmo, dados) in enumerate(
        resultados.items()
    ):
        intervalos, _ = dados

        for nome, inicio, duracao in intervalos:
            ax.barh(
                posicao,
                duracao,
                left=inicio,
                height=0.5,
                color=cores[nome],
                edgecolor="white"
            )

            ax.text(
                inicio + duracao / 2,
                posicao,
                nome,
                ha="center",
                va="center",
                fontsize=8
            )

    tempo_total = max(
        sum(duracao for _, _, duracao in intervalos)
        for intervalos, _ in resultados.values()
    )

    ax.set_yticks(range(len(resultados)))
    ax.set_yticklabels(resultados.keys())
    ax.invert_yaxis()

    ax.set_xlim(0, tempo_total)
    ax.set_xticks(
        range(0, tempo_total + 1, max(1, tempo_total // 35))
    )

    ax.set_xlabel("Unidades de tempo")
    ax.set_title("Comparacao de escalonamento: RM e EDF")

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

    legenda = [
        Patch(facecolor=cor, label=nome)
        for nome, cor in cores.items()
    ]

    ax.legend(
        handles=legenda,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.25),
        ncol=min(5, len(legenda))
    )

    Path("images").mkdir(exist_ok=True)

    plt.tight_layout()
    plt.savefig(
        "images/gantt.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("\nGrafico salvo em images/gantt.png")


def main():
    if len(sys.argv) != 2:
        print(
            "Uso: python scripts/analise.py "
            "<arquivo_de_entrada>"
        )
        sys.exit(1)

    demanda = calcular_demanda(sys.argv[1])

    print(f"Demanda teorica da CPU: {demanda:.2f}%")

    resultados = {
        "RM": ler_relatorio("rate_aao.out"),
        "EDF": ler_relatorio("edf_aao.out")
    }

    for algoritmo, dados in resultados.items():
        intervalos, estatisticas = dados

        mostrar_estatisticas(
            algoritmo,
            intervalos,
            estatisticas
        )

    gerar_grafico(resultados)


if __name__ == "__main__":
    main()
