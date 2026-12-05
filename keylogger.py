

from pathlib import Path
from datetime import datetime


# Diretório exclusivo do laboratório
PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_RESULTADOS = PASTA_PROJETO / "resultados"

ARQUIVO_RESULTADO = PASTA_RESULTADOS / "registro_simulado.txt"


def preparar_ambiente():
    """Cria a pasta de resultados, caso ainda não exista."""
    PASTA_RESULTADOS.mkdir(parents=True, exist_ok=True)


def registrar_texto():
    """Solicita um texto voluntário ao usuário."""
    print("=== SIMULADOR EDUCACIONAL DE KEYLOGGER ===")
    print("Este programa registra somente o texto digitado aqui.")
    print("Nenhuma tecla é capturada fora deste programa.\n")

    texto = input("Digite um texto para a simulação: ")

    return texto


def salvar_registro(texto):
    """Salva o texto informado voluntariamente pelo usuário."""
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with ARQUIVO_RESULTADO.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"Data e hora: {data_hora}\n")
        arquivo.write(f"Texto informado: {texto}\n")
        arquivo.write("-" * 50 + "\n")

    print("\nRegistro salvo com sucesso.")
    print(f"Arquivo: {ARQUIVO_RESULTADO}")


def main():
    preparar_ambiente()

    texto = registrar_texto()

    if texto.strip():
        salvar_registro(texto)
    else:
        print("\nNenhum texto foi informado. Nada foi registrado.")


if __name__ == "__main__":
    main()

