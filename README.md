
# Scheduler — Escalonamento de Tarefas

Simulador de escalonamento de tarefas periódicas desenvolvido em C como projeto acadêmico da disciplina de Infraestrutura de Software do curso de Ciência da Computação da CESAR School.

O projeto implementa os algoritmos Rate-Monotonic (RM) e Earliest Deadline First (EDF), permitindo analisar diferentes políticas de escalonamento em sistemas de tempo real.

A aplicação também conta com scripts em Python para análise dos resultados, geração de gráficos de Gantt e testes automatizados.

## Algoritmos implementados

### Rate-Monotonic (RM)

Algoritmo de escalonamento preemptivo com prioridade estática, definida de acordo com o período de cada tarefa. Tarefas com períodos menores possuem maior prioridade.

### Earliest Deadline First (EDF)

Algoritmo de escalonamento preemptivo com prioridade dinâmica, que seleciona a tarefa com o deadline absoluto mais próximo.

| Característica | RM | EDF |
|---|---|---|
| Prioridade | Estática | Dinâmica |
| Critério de seleção | Menor período | Deadline mais próximo |
| Preemptivo | Sim | Sim |

## Visualização do escalonamento

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/gantt-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="images/gantt-light.svg">
    <img alt="Comparação entre RM e EDF" src="images/gantt-light.svg" width="950">
  </picture>
</p>

O gráfico é gerado automaticamente a partir dos relatórios de execução, utilizando Python e Matplotlib.

## Funcionalidades

- Simulação de tarefas periódicas em um único processador.
- Escalonamento preemptivo utilizando RM e EDF.
- Gerenciamento de prioridades e deadlines.
- Controle do tempo restante de execução das tarefas.
- Identificação de deadlines perdidos.
- Identificação de períodos de ociosidade da CPU.
- Geração de relatórios de execução.
- Cálculo da demanda teórica e da ocupação efetiva da CPU.
- Visualização dos resultados por meio de gráficos de Gantt.
- Validação de entradas e testes automatizados.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| C | Implementação dos algoritmos de escalonamento |
| Python | Processamento e análise dos relatórios |
| Matplotlib | Visualização dos resultados |
| Unittest | Testes automatizados |
| Makefile | Automatização da compilação |
| Linux (WSL) | Ambiente de desenvolvimento |
| Git e GitHub | Versionamento de código |

## Estrutura do projeto

```text
Escalonamento/
├── examples/
│   ├── carga_normal.txt
│   ├── carga_alta.txt
│   ├── comparacao.txt
│   └── diferenca_rm_edf.txt
├── images/
│   └── gantt.png
├── scripts/
│   └── analise.py
├── tests/
│   └── test_scheduler.py
├── escalonamento.c
├── Makefile
├── evidencias.log
├── requirements.txt
├── .gitignore
└── README.md
```

## Compilação e execução

### Requisitos

- Linux ou WSL.
- Compilador C (GCC).
- Make.
- Python 3.
- Matplotlib.

Clone o repositório:

```bash
git clone https://github.com/arthurdalmeida/Escalonamento.git
cd Escalonamento
```

Compile o simulador:

```bash
make
```

Execute o algoritmo Rate-Monotonic:

```bash
./scheduler rate examples/diferenca_rm_edf.txt
```

Execute o algoritmo Earliest Deadline First:

```bash
./scheduler edf examples/diferenca_rm_edf.txt
```

## Formato do arquivo de entrada

A primeira linha representa o tempo total da simulação. As linhas seguintes contêm os parâmetros de cada tarefa:

```text
<nome> <periodo> <deadline> <burst>
```

| Parâmetro | Descrição |
|---|---|
| Nome | Identificador da tarefa |
| Período | Intervalo entre liberações consecutivas |
| Deadline | Prazo relativo para conclusão |
| Burst | Tempo de processamento necessário |

Exemplo:

```text
35
T1 5 5 2
T2 7 7 4
```

Nesse cenário, duas tarefas periódicas são escalonadas durante 35 unidades de tempo.

O programa valida os parâmetros de entrada, garantindo que o período, o deadline e o burst sejam positivos, que o deadline não seja superior ao período e que o burst não seja superior ao deadline.

## Cenários de simulação

O diretório `examples/` contém quatro configurações para avaliar o comportamento dos algoritmos.

| Cenário | Demanda teórica da CPU |
|---|---:|
| Carga normal | 95% |
| Carga alta | 150% |
| Comparação | 90% |
| Diferença entre RM e EDF | 97,14% |

A demanda teórica é calculada pela soma das razões entre o tempo de processamento e o período de cada tarefa:

$$U = \sum_{i=1}^{n}\frac{C_i}{T_i}$$

Onde:

- $C_i$: tempo de processamento da tarefa.
- $T_i$: período da tarefa.
- $U$: demanda teórica de utilização da CPU.

Valores superiores a 100% indicam uma demanda de processamento superior à capacidade de um único processador.

## Análise comparativa

Os resultados abaixo foram obtidos utilizando o arquivo `examples/diferenca_rm_edf.txt`.

### Configuração

| Tarefa | Período | Deadline | Burst |
|---|---:|---:|---:|
| T1 | 5 | 5 | 2 |
| T2 | 7 | 7 | 4 |

- Tempo de simulação: 35 unidades.
- Demanda teórica da CPU: 97,14%.

### Resultados

| Indicador | RM | EDF |
|---|---:|---:|
| Tempo total | 35 | 35 |
| Tempo de CPU ocupada | 33 | 34 |
| Tempo de CPU ociosa | 2 | 1 |
| Ocupação efetiva da CPU | 94,29% | 97,14% |
| Instâncias concluídas | 11 | 12 |
| Deadlines perdidos | 1 | 0 |
| Instâncias encerradas | 0 | 0 |

Nesse cenário, o algoritmo EDF concluiu todas as instâncias dentro dos prazos estabelecidos, enquanto o RM apresentou uma perda de deadline.

A diferença está relacionada ao mecanismo de atribuição de prioridades. Enquanto o RM utiliza prioridades fixas, o EDF ajusta a seleção das tarefas de acordo com seus deadlines absolutos.

Os resultados demonstram o comportamento dos algoritmos para o conjunto de tarefas testado.

## Análise de dados e geração de gráficos

O script `scripts/analise.py` processa os relatórios gerados pelo simulador, calcula as métricas de utilização da CPU e gera um gráfico comparativo de Gantt.

Crie e ative um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute os dois algoritmos com o mesmo arquivo de entrada:

```bash
./scheduler rate examples/diferenca_rm_edf.txt
./scheduler edf examples/diferenca_rm_edf.txt
```

Execute o script de análise:

```bash
python scripts/analise.py examples/diferenca_rm_edf.txt
```

O gráfico será salvo em:

```text
images/gantt.png
```

A ocupação efetiva da CPU é calculada pela relação entre o tempo ocupado e o tempo total da simulação.

## Testes automatizados

O projeto possui nove testes automatizados desenvolvidos com a biblioteca Unittest do Python.

Os testes verificam:

- Execução do algoritmo RM.
- Execução do algoritmo EDF.
- Rejeição de algoritmos inválidos.
- Validação do período.
- Validação do deadline.
- Validação do burst.
- Tratamento de arquivos sem tarefas.
- Cenário em que o EDF não perde deadlines.
- Cenário em que o RM apresenta perda de deadline.

Para executar:

```bash
python3 -m unittest discover -s tests -v
```

Resultado obtido:

```text
Ran 9 tests in 0.061s

OK
```

Os nove testes foram executados com sucesso.

## Arquivos de saída

| Arquivo | Descrição |
|---|---|
| `rate_aao.out` | Relatório de execução do Rate-Monotonic |
| `edf_aao.out` | Relatório de execução do EDF |
| `images/gantt.png` | Gráfico comparativo dos algoritmos |

Os relatórios apresentam os intervalos de execução, os períodos de ociosidade e as estatísticas individuais das tarefas.

## Conceitos aplicados

- Escalonamento preemptivo.
- Sistemas operacionais e sistemas de tempo real.
- Prioridades estáticas e dinâmicas.
- Simulação em tempo discreto.
- Gerenciamento de deadlines.
- Alocação dinâmica de memória.
- Estruturas de dados.
- Manipulação e processamento de arquivos.
- Expressões regulares.
- Análise e visualização de dados.
- Testes automatizados.
- Gerenciamento de dependências.
- Versionamento de código.

## Autor

Arthur de Almeida Oliveira

[GitHub](https://github.com/arthurdalmeida) | [LinkedIn](https://www.linkedin.com/in/arthurdalmeida/)

