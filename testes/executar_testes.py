#!/usr/bin/env python3
"""
Script automatizado de testes para o AFD — Tema 11: Robô no Labirinto.
Executa todas as palavras obrigatórias e próprias definidas em palavras_teste.json
e compara o resultado obtido com o resultado esperado.
"""

import json
import os
import sys

# Garante importação do módulo em src/
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "src"))

from automato_labirinto import executar_automato, formatar_caminho


def main() -> int:
    caminho_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "palavras_teste.json")
    with open(caminho_json, "r", encoding="utf-8") as f:
        casos = json.load(f)

    total = len(casos)
    aprovados = 0
    falhas = 0

    print("=" * 102)
    print("SUÍTE DE TESTES AUTOMATIZADOS — TEMA 11: ROBÔ NO LABIRINTO (AFD)")
    print("=" * 102)
    print(f"{'#':<3} | {'Cat.':<11} | {'Palavra':<15} | {'Esperado':<8} | {'Obtido':<8} | {'Status':<7} | Caminho de Estados")
    print("-" * 102)

    for i, caso in enumerate(casos, start=1):
        palavra = caso["palavra"]
        esperado = caso["esperado"]
        categoria = caso["categoria"]

        obtido, caminho, _ = executar_automato(palavra)
        bateu = (obtido == esperado)

        if bateu:
            aprovados += 1
        else:
            falhas += 1

        palavra_fmt = "ε (vazia)" if palavra == "" else repr(palavra)
        esp_fmt = "ACEITA" if esperado else "REJEITA"
        obt_fmt = "ACEITA" if obtido else "REJEITA"
        status = "OK" if bateu else "FALHOU"

        print(
            f"{i:02d}  | {categoria:<11} | {palavra_fmt:<15} | {esp_fmt:<8} | {obt_fmt:<8} | {status:<7} | {formatar_caminho(caminho)}"
        )

    print("=" * 102)
    print(f"Resumo: {aprovados}/{total} testes passaram ({falhas} falhas).")
    print("=" * 102)

    return 0 if falhas == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
