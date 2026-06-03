# README - Execucao dos Notebooks (Neural ODE)

Este guia cobre a execucao dos dois notebooks principais do projeto:

- `notebook/neural_logistic_ode_pipe_final.ipynb`
- `notebook/neural_massa_mola_pipe_final.ipynb`
- `notebook/sindy_pipe_logistic.ipynb`(Análise extra)

## 1) Pre-requisitos

- Python 3.10+
- `uv` instalado (recomendado) ou `pip`
- Jupyter Notebook/Lab

## 2) Configuracao do ambiente

No diretorio raiz do projeto (`neural_ode_numerical`), escolha uma opcao.

### Opcao A (recomendada): uv

```bash
uv sync
```

Isso cria o ambiente virtual e instala as dependencias do `pyproject.toml` e `uv.lock`.

### Opcao B: pip

Modo rapido com `requirements.txt`:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

Se quiser em uma linha (Linux/macOS):

```bash
python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

## 3) Registrar kernel do ambiente (opcional, recomendado)

Com o ambiente ativo:

```bash
python -m ipykernel install --user --name neural-ode-numerical --display-name "Python (neural-ode-numerical)"
```

## 4) Rodar os notebooks

Ainda na raiz do projeto, inicie o Jupyter:

```bash
jupyter lab
```

ou

```bash
jupyter notebook
```

Abra e execute, na ordem desejada:

1. `notebook/neural_logistic_ode_pipe_final.ipynb`
2. `notebook/neural_massa_mola_pipe_final.ipynb`

Recomendacao: use `Run All` em cada notebook para garantir reproducibilidade.

## 5) Saidas esperadas

Arquivos gerados (modelos, metricas e figuras) sao salvos em:

- `notebook/outputs/neural_ode_pipe/`
- `notebook/outputs/sistema_massa_mola/`

## 6) Troubleshooting rapido

- Kernel nao aparece no Jupyter:
  - Execute novamente o comando de `ipykernel install`.
- Erro de pacote faltante:
  - Rode `uv sync` (ou `pip install -r requirements.txt`) novamente.
- Problemas com GPU/CUDA:
  - O projeto referencia `torch` com indice CUDA no `pyproject.toml`.
  - Se sua maquina nao tiver CUDA compativel, prefira ambiente CPU via `requirements.txt` ou ajuste manual da versao do `torch`.

## 7) Observacao

Os notebooks podem demorar para treinar alguns cenarios. Se quiser apenas validar execucao, rode uma celula inicial de importacao e uma celula curta de teste antes do `Run All`.
