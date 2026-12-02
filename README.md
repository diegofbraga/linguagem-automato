# Trabalho Prático de LFA — Tema 11: Robô no Labirinto (AFD)

**Disciplina:** Linguagens Formais e Autômatos (2026.2)  
**Professor:** Prof. Dr. Leonardo Angelo  
**Instituição:** Centro Universitário de João Pessoa (UNIPÊ) — Ciência da Computação  
**Integrantes:** 
Ana Luiza Brandão
| Diego Braga Fong  
| Diego Feitosa
| Lucas Espíndola
| José Kleyton
---

## Sobre o Projeto

Este projeto implementa um **Autômato Finito Determinístico (AFD)** explícito para o **Tema 11 — Robô no Labirinto**. O robô navega em uma grade $4 \times 4$ com paredes (`#`), iniciando em `I` `(0,0)` e devendo encerrar sua sequência de movimentos em `F` `(3,3)` sem sair da grade nem colidir com paredes.

```text
Linha 0:  I  .  #  .
Linha 1:  .  .  #  .
Linha 2:  #  .  .  .
Linha 3:  .  #  .  F
```

- **Alfabeto:** $\Sigma = \{N, S, L, O\}$
- **Estados:** 11 estados alcançáveis (`q00` a `q33`, excluindo paredes e a célula isolada `(3,0)`) + 1 estado poço (`q_erro`).
- **Conformidade:** Implementação pura em Python 3 (sem bibliotecas de expressões regulares nem bibliotecas externas), com `Q`, `SIGMA`, `DELTA`, `Q0` e `F` declarados explicitamente no código.

---

## Estrutura do Pacote

```text
GRUPO_TEMA11_ROBO_LABIRINTO/
├── README.md                  # Instruções de execução e identificação
├── src/
│   └── automato_labirinto.py  # Implementação explícita do AFD
├── testes/
│   ├── palavras_teste.json    # 8 palavras obrigatórias + 20 próprias (10 aceitas, 10 rejeitadas)
│   └── executar_testes.py     # Script automático de validação
└── docs/
    ├── diagrama.png           # Diagrama completo de transições do AFD
    └── relatorio.pdf          # Relatório técnico (entregue em conjunto)
```

---

## Requisitos

- **Python 3.8+** (usa apenas a biblioteca padrão, nenhuma instalação via `pip` é necessária).
- Rode os comandos a partir da pasta raiz do projeto (onde está este README).
- **No Windows**, troque `python3` por `python` (ou `py`) em todos os comandos abaixo.

---

## Como Executar

### 1. Rodar a suíte completa de testes (28 casos)

```bash
python3 testes/executar_testes.py
```

### 2. Executar o autômato em modo interativo (terminal)

```bash
python3 src/automato_labirinto.py
```

Digite sequências de comandos (ex.: `LSSLLS`, `SLSLSL`, pressione Enter vazio para testar `ε`, ou digite `sair` para encerrar).

> **Atenção:** a entrada é lida exatamente como digitada. Letras minúsculas e espaços (inclusive um espaço no fim da linha) estão fora de Σ = {N, S, L, O} e levam ao estado poço `q_erro`, então a palavra é rejeitada. Isso é proposital (ver relatório, seção 7).

### 3. Testar palavras diretamente via linha de comando

```bash
python3 src/automato_labirinto.py LSSLLS SLSLSL LL O ε
```
