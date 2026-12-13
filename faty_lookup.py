#!/usr/bin/env python3
"""FATY LOOKUP - consulta de IP direto no terminal (somente biblioteca padrão)."""

import json
import os
import sys
import urllib.parse
import urllib.request

AZUL = "\033[94m"
NEGRITO = "\033[1m"
RESET = "\033[0m"

BANNER = r"""
$$$$$$$$\  $$$$$$\ $$$$$$$$\ $$\     $$\ 
$$  _____|$$  __$$\\__$$  __|\$$\   $$  |
$$ |      $$ /  $$ |  $$ |    \$$\ $$  / 
$$$$$\    $$$$$$$$ |  $$ |     \$$$$  /  
$$  __|   $$  __$$ |  $$ |      \$$  /   
$$ |      $$ |  $$ |  $$ |       $$ |    
$$ |      $$ |  $$ |  $$ |       $$ |    
\__|      \__|  \__|  \__|       \__|                                                     
"""

CAMPOS = [
    ("query", "IP"),
    ("reverse", "DNS reverso"),
    ("continent", "Continente"),
    ("country", "País"),
    ("countryCode", "Código do país"),
    ("regionName", "Estado/Região"),
    ("city", "Cidade"),
    ("zip", "CEP"),
    ("lat", "Latitude"),
    ("lon", "Longitude"),
    ("timezone", "Fuso horário"),
    ("currency", "Moeda"),
    ("isp", "Provedor (ISP)"),
    ("org", "Organização"),
    ("as", "ASN"),
    ("mobile", "Rede móvel"),
    ("proxy", "Proxy/VPN/Tor"),
    ("hosting", "Hospedagem/DC"),
]


def preparar_terminal():
    """Ativa cores ANSI no Windows, força UTF-8 e pinta tudo de azul."""
    if os.name == "nt":
        os.system("")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(AZUL, end="")


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")
    print(AZUL + NEGRITO + BANNER + RESET + AZUL)


def consultar(alvo):
    """Consulta a API ip-api.com. Alvo vazio retorna o seu próprio IP."""
    campos = "status,message," + ",".join(chave for chave, _ in CAMPOS)
    url = (
        f"http://ip-api.com/json/{urllib.parse.quote(alvo, safe='')}"
        f"?fields={campos}&lang=pt-BR"
    )
    with urllib.request.urlopen(url, timeout=10) as resposta:
        return json.load(resposta)


def mostrar(dados):
    linha = "═" * 52
    print("\n" + linha)
    for chave, rotulo in CAMPOS:
        valor = dados.get(chave)
        if isinstance(valor, bool):
            valor = "Sim" if valor else "Não"
        if valor is None or valor == "":
            valor = "-"
        print(f" {rotulo:<18}: {valor}")
    if dados.get("lat") is not None and dados.get("lon") is not None:
        print(f" {'Mapa':<18}: https://www.google.com/maps?q={dados['lat']},{dados['lon']}")
    print(linha)
    print(" Obs.: a localização por IP é aproximada.\n")


def main():
    preparar_terminal()
    limpar_tela()
    try:
        while True:
            print(" Digite um IP ou algum dominio de algum site: (Enter = seu IP | Para limpar = clear | Para sair = exit)")
            alvo = input(" $-> ").strip()

            if alvo.lower() in ("sair", "exit", "q"):
                break
            if alvo.lower() in ("limpar", "clear", "cls"):
                limpar_tela()
                continue

            try:
                dados = consultar(alvo)
            except (OSError, ValueError) as erro:
                print(f"\n [!] Erro na consulta: {erro}\n")
                continue

            if dados.get("status") != "success":
                print(f"\n [!] Falha: {dados.get('message', 'erro desconhecido')}\n")
                continue

            mostrar(dados)
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        print(" Até mais!" + RESET)


if __name__ == "__main__":
    main()
