"""
Exemplo de criptografia simétrica com Fernet, só pra entender o
conceito usado em ransomware. Cripta/descripta arquivos de teste.

Uso:
    python3 01-cripto-exemplo.py gerar-chave
    python3 01-cripto-exemplo.py criar-arquivos-teste
    python3 01-cripto-exemplo.py criptografar
    python3 01-cripto-exemplo.py descriptografar
"""

import sys
import os
from cryptography.fernet import Fernet

PASTA_TESTE = "arquivos_teste"
ARQUIVO_CHAVE = "chave.key"


def gerar_chave():
    chave = Fernet.generate_key()
    with open(ARQUIVO_CHAVE, "wb") as f:
        f.write(chave)
    print(f"[*] Chave salva em '{ARQUIVO_CHAVE}'")


def criar_arquivos_teste():
    os.makedirs(PASTA_TESTE, exist_ok=True)
    for i in range(1, 4):
        with open(os.path.join(PASTA_TESTE, f"documento_teste_{i}.txt"), "w") as f:
            f.write(f"Conteúdo de teste do arquivo {i}.\n")
    print(f"[*] Arquivos de teste criados em '{PASTA_TESTE}/'")


def carregar_chave():
    if not os.path.exists(ARQUIVO_CHAVE):
        print("[!] Rode 'gerar-chave' primeiro.")
        sys.exit(1)
    with open(ARQUIVO_CHAVE, "rb") as f:
        return f.read()


def processar_arquivos(funcao, verbo):
    fernet = Fernet(carregar_chave())
    if not os.path.isdir(PASTA_TESTE):
        print(f"[!] Pasta '{PASTA_TESTE}' não existe. Rode 'criar-arquivos-teste'.")
        sys.exit(1)

    for nome in [f for f in os.listdir(PASTA_TESTE) if f.endswith(".txt")]:
        caminho = os.path.join(PASTA_TESTE, nome)
        with open(caminho, "rb") as f:
            dados = f.read()
        try:
            dados = funcao(fernet, dados)
        except Exception:
            print(f"[!] Erro ao processar '{nome}'")
            continue
        with open(caminho, "wb") as f:
            f.write(dados)
        print(f"[*] {verbo}: {nome}")


def criptografar():
    processar_arquivos(lambda f, d: f.encrypt(d), "Criptografado")


def descriptografar():
    processar_arquivos(lambda f, d: f.decrypt(d), "Descriptografado")


if __name__ == "__main__":
    comandos = {
        "gerar-chave": gerar_chave,
        "criar-arquivos-teste": criar_arquivos_teste,
        "criptografar": criptografar,
        "descriptografar": descriptografar,
    }
    if len(sys.argv) != 2 or sys.argv[1] not in comandos:
        print(__doc__)
        sys.exit(1)
    comandos[sys.argv[1]]()
