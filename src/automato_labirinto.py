#!/usr/bin/env python3
"""
Trabalho Prático de Linguagens Formais e Autômatos (LFA) — 2026.2
Tema 11: Robô no Labirinto (AFD)

Implementação explícita do Autômato Finito Determinístico (AFD) para o mapa 4x4:
    Linha 0: I . # .
    Linha 1: . . # .
    Linha 2: # . . .
    Linha 3: . # . F

Regras atendidas:
- Definição explícita de Q, SIGMA, DELTA, Q0 e F.
- Sem bibliotecas de expressões regulares ou atalhos de cálculo de coordenadas.
- Transições inválidas e símbolos fora do alfabeto levam ao estado poço (q_erro).
- Exibe aceitação/rejeição, posição do robô a cada passo e caminho completo de estados.
"""

import sys
from typing import Dict, List, Set, Tuple

# =============================================================================
# DEFINIÇÃO FORMAL EXPLÍCITA DO AFD: M = (Q, SIGMA, DELTA, Q0, F)
# =============================================================================

# Conjunto finito de estados (11 células alcançáveis + 1 estado de erro/poço)
Q: Set[str] = {
    "q00", "q01", "q03",
    "q10", "q11", "q13",
    "q21", "q22", "q23",
    "q32", "q33",
    "q_erro",
}

# Alfabeto de entrada: N (Norte/sobe), S (Sul/desce), L (Leste/direita), O (Oeste/esquerda)
SIGMA: Set[str] = {"N", "S", "L", "O"}

# Estado inicial (posição I = linha 0, coluna 0)
Q0: str = "q00"

# Conjunto de estados de aceitação (posição F = linha 3, coluna 3)
F: Set[str] = {"q33"}

# Significado semântico de cada estado (para exibição passo a passo)
DESCRICAO_ESTADOS: Dict[str, str] = {
    "q00": "Posição (0, 0) — Início (I)",
    "q01": "Posição (0, 1) — Célula livre",
    "q03": "Posição (0, 3) — Beco sem saída no canto superior direito",
    "q10": "Posição (1, 0) — Célula livre",
    "q11": "Posição (1, 1) — Saída do quadrante superior esquerdo",
    "q13": "Posição (1, 3) — Corredor vertical direito",
    "q21": "Posição (2, 1) — Ponte entre o quadrante superior e o inferior",
    "q22": "Posição (2, 2) — Bifurcação central rumo ao destino",
    "q23": "Posição (2, 3) — Acesso superior ao destino e ao corredor direito",
    "q32": "Posição (3, 2) — Acesso esquerdo ao destino",
    "q33": "Posição (3, 3) — Destino final (F)",
    "q_erro": "Estado de Erro (Poço) — Colisão com parede, saída da grade ou símbolo inválido",
}

# Função de transição total: DELTA[estado][simbolo] -> proximo_estado
DELTA: Dict[str, Dict[str, str]] = {
    "q00": {"N": "q_erro", "S": "q10",    "L": "q01",    "O": "q_erro"},
    "q01": {"N": "q_erro", "S": "q11",    "L": "q_erro", "O": "q00"},
    "q03": {"N": "q_erro", "S": "q13",    "L": "q_erro", "O": "q_erro"},
    "q10": {"N": "q00",    "S": "q_erro", "L": "q11",    "O": "q_erro"},
    "q11": {"N": "q01",    "S": "q21",    "L": "q_erro", "O": "q10"},
    "q13": {"N": "q03",    "S": "q23",    "L": "q_erro", "O": "q_erro"},
    "q21": {"N": "q11",    "S": "q_erro", "L": "q22",    "O": "q_erro"},
    "q22": {"N": "q_erro", "S": "q32",    "L": "q23",    "O": "q21"},
    "q23": {"N": "q13",    "S": "q33",    "L": "q_erro", "O": "q22"},
    "q32": {"N": "q22",    "S": "q_erro", "L": "q33",    "O": "q_erro"},
    "q33": {"N": "q23",    "S": "q_erro", "L": "q_erro", "O": "q32"},
    "q_erro": {"N": "q_erro", "S": "q_erro", "L": "q_erro", "O": "q_erro"},
}


def validar_definicao() -> None:
    """
    Confere se a 5-tupla é consistente antes de executar qualquer palavra:
    Q0 e F estão em Q, todo estado de Q tem linha na tabela DELTA,
    a função de transição é total (todo símbolo de SIGMA definido) e
    todo destino pertence a Q. Evita erro de digitação ao alterar a tabela.
    """
    erros: List[str] = []
    if Q0 not in Q:
        erros.append(f"Estado inicial {Q0} não pertence a Q")
    for f in F:
        if f not in Q:
            erros.append(f"Estado final {f} não pertence a Q")
    for estado in Q:
        if estado not in DELTA:
            erros.append(f"Estado {estado} sem linha na tabela DELTA")
            continue
        for simbolo in SIGMA:
            if simbolo not in DELTA[estado]:
                erros.append(f"DELTA({estado}, {simbolo}) não definida")
            elif DELTA[estado][simbolo] not in Q:
                erros.append(f"DELTA({estado}, {simbolo}) = {DELTA[estado][simbolo]} não pertence a Q")
    for estado in DELTA:
        if estado not in Q:
            erros.append(f"Estado {estado} está em DELTA mas não em Q")
    if erros:
        raise ValueError("Definição do AFD inconsistente:\n  " + "\n  ".join(erros))


validar_definicao()


def executar_automato(palavra: str) -> Tuple[bool, List[str], List[Tuple[str, str, str]]]:
    """
    Processa a palavra símbolo por símbolo no AFD.

    Retorna:
        - aceita (bool): True se terminar em estado pertencente a F, False caso contrário.
        - caminho (List[str]): sequência de estados visitados (iniciando em Q0).
        - passos (List[Tuple[str, str, str]]): lista de (estado_atual, simbolo, proximo_estado).
    """
    estado_atual = Q0
    caminho = [estado_atual]
    passos: List[Tuple[str, str, str]] = []

    for simbolo in palavra:
        if simbolo in SIGMA:
            proximo_estado = DELTA[estado_atual][simbolo]
        else:
            # Símbolo fora do alfabeto transita explicitamente para o estado poço
            proximo_estado = "q_erro"
        passos.append((estado_atual, simbolo, proximo_estado))
        estado_atual = proximo_estado
        caminho.append(estado_atual)

    aceita = estado_atual in F
    return aceita, caminho, passos


def formatar_caminho(caminho: List[str]) -> str:
    return " -> ".join(caminho)


def exibir_execucao(palavra: str) -> None:
    aceita, caminho, passos = executar_automato(palavra)
    exibicao_palavra = "ε (vazia)" if palavra == "" else palavra

    print("=" * 68)
    print(f"Palavra analisada : {exibicao_palavra}")
    print(f"Estado inicial    : {Q0} ({DESCRICAO_ESTADOS[Q0]})")

    if not passos:
        print("Passos            : Nenhum comando lido (palavra vazia).")
    else:
        print("Passos executados :")
        for idx, (origem, simbolo, destino) in enumerate(passos, start=1):
            aviso = " [símbolo fora de Σ]" if simbolo not in SIGMA else ""
            print(
                f"  {idx:02d}. {origem} --({simbolo})--> {destino}  "
                f"| {DESCRICAO_ESTADOS[destino]}{aviso}"
            )

    print(f"Caminho de estados: {formatar_caminho(caminho)}")
    print(f"Resultado         : {'ACEITA (o robô chegou em F!)' if aceita else 'REJEITA (o robô não terminou em F)'}")
    print("=" * 68)


def main() -> None:
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            palavra = "" if arg in ("ε", "epsilon", "vazia") else arg
            exibir_execucao(palavra)
        return

    print("AFD — Tema 11: Robô no Labirinto (Grade 4x4)")
    print("Alfabeto: N (sobe), S (desce), L (direita), O (esquerda)")
    print("Digite uma sequência de comandos (Enter vazio testa ε; 'sair' encerra).")
    print()

    while True:
        try:
            entrada = input("Comandos > ")
        except EOFError:
            break
        if entrada.strip().lower() == "sair":
            break
        exibir_execucao(entrada)


if __name__ == "__main__":
    main()
