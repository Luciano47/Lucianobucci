"""Linha do tempo de estudos e projetos de Luciano Alves Bucci.

Agrupa os temas estudados por fase e mostra a evolução.
Rode com: python3 luciano_bucci.py          (demonstração)
          python3 luciano_bucci.py --teste  (autoteste)
"""

import sys

# Fases de estudo (ordem da trajetória, sem datas inventadas de calendário)
LINHA_DO_TEMPO = [
    ("Fundamentos", ["HTML/CSS", "JavaScript", "Git e GitHub", "Java (DIO)"]),
    ("Python", ["simuladores industriais GLP", "finanças pessoais",
                "controle de vendas", "eletrotécnica"]),
    ("PHP e segurança de código", ["analisador de segurança PHP",
                                   "auditoria e scanners de vulnerabilidade",
                                   "login seguro e vacina contra injeção SQL"]),
    ("Segurança de dados + ciência de dados",
     ["detecção de ataques em logs", "pandas e score de suspeita por IP",
      "Isolation Forest", "séries temporais", "alertas automáticos",
      "classificação supervisionada"]),
    ("C++", ["monitor de integridade de arquivos",
             "rate limiter anti-brute force",
             "sinalizador de banco exposto"]),
    ("Node e web", ["primeira aula de Node", "blog em HTML/CSS/JS",
                    "servidor HTTP em Node puro"]),
]


def total_temas(linha):
    return sum(len(temas) for _, temas in linha)


def fase_com_mais_temas(linha):
    return max(linha, key=lambda item: len(item[1]))[0]


def montar_linha_do_tempo(linha):
    saida = ["📚 Linha do tempo de estudos — Luciano Alves Bucci", ""]
    for numero, (fase, temas) in enumerate(linha, start=1):
        saida.append(f"{numero}. {fase}")
        for tema in temas:
            saida.append(f"     - {tema}")
    saida += ["",
              f"Fases: {len(linha)} | Temas estudados: {total_temas(linha)}",
              f"Fase com mais temas: {fase_com_mais_temas(linha)}"]
    return "\n".join(saida)


def teste():
    assert len(LINHA_DO_TEMPO) == 6
    assert total_temas(LINHA_DO_TEMPO) == 23
    assert fase_com_mais_temas(LINHA_DO_TEMPO) == \
        "Segurança de dados + ciência de dados"
    texto = montar_linha_do_tempo(LINHA_DO_TEMPO)
    assert "Luciano Alves Bucci" in texto
    assert "Isolation Forest" in texto
    # ordem da trajetória: fundamentos primeiro, Node por último
    assert LINHA_DO_TEMPO[0][0] == "Fundamentos"
    assert LINHA_DO_TEMPO[-1][0] == "Node e web"
    print("OK - luciano_bucci.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        print(montar_linha_do_tempo(LINHA_DO_TEMPO))
