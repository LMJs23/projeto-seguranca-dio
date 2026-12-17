
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "registro_demo.txt"

print("DEMONSTRACAO EDUCACIONAL DE KEYLOGGER")
print("Digite uma mensagem de teste.")
print("Digite SAIR para encerrar.")

while True:
    texto = input("\nSua entrada: ")

    if texto.upper() == "SAIR":
        print("Demonstracao encerrada.")
        break

    horario = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with LOG_FILE.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{horario}] {texto}\n")

    print("Entrada registrada com sucesso!")
