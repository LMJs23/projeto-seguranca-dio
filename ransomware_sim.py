
from pathlib import Path
from cryptography.fernet import Fernet

BASE_DIR = Path(__file__).resolve().parent
LAB_DIR = BASE_DIR / "lab_files"
KEY_FILE = BASE_DIR / "key.key"


def preparar_ambiente():
    LAB_DIR.mkdir(exist_ok=True)

    exemplos = {
        "arquivo1.txt": "Arquivo ficticio de teste.",
        "arquivo2.txt": "Simulacao educacional de seguranca."
    }

    for nome, conteudo in exemplos.items():
        arquivo = LAB_DIR / nome
        if not arquivo.exists():
            arquivo.write_text(conteudo, encoding="utf-8")


def criptografar():
    if not KEY_FILE.exists():
        KEY_FILE.write_bytes(Fernet.generate_key())

    fernet = Fernet(KEY_FILE.read_bytes())

    for arquivo in LAB_DIR.glob("*.txt"):
        arquivo.write_bytes(fernet.encrypt(arquivo.read_bytes()))
        arquivo.rename(arquivo.with_suffix(".encrypted"))

    print("Arquivos de teste criptografados!")


def descriptografar():
    if not KEY_FILE.exists():
        print("Chave nao encontrada!")
        return

    fernet = Fernet(KEY_FILE.read_bytes())

    for arquivo in LAB_DIR.glob("*.encrypted"):
        arquivo.write_bytes(fernet.decrypt(arquivo.read_bytes()))
        arquivo.rename(arquivo.with_suffix(".txt"))

    print("Arquivos recuperados!")


if __name__ == "__main__":
    preparar_ambiente()

    print("SIMULADOR EDUCACIONAL")
    print("1 - Criptografar")
    print("2 - Descriptografar")

    opcao = input("Escolha: ")

    if opcao == "1":
        criptografar()
    elif opcao == "2":
        descriptografar()
    else:
        print("Opcao invalida!")
