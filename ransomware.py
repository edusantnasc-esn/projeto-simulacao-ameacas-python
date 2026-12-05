
from pathlib import Path
from cryptography.fernet import Fernet


# Diretório exclusivo para os arquivos de teste
PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_TESTES = PASTA_PROJETO / "arquivos_teste"
PASTA_RESULTADOS = PASTA_PROJETO / "resultados"

ARQUIVO_ORIGINAL = PASTA_TESTES / "arquivo_original.txt"
ARQUIVO_CRIPTOGRAFADO = PASTA_RESULTADOS / "arquivo_criptografado.txt"
ARQUIVO_DESCRIPTOGRAFADO = PASTA_RESULTADOS / "arquivo_recuperado.txt"
ARQUIVO_CHAVE = PASTA_RESULTADOS / "chave_teste.key"


def validar_ambiente():
    """Verifica se os diretórios e o arquivo de teste existem."""
    PASTA_TESTES.mkdir(exist_ok=True)
    PASTA_RESULTADOS.mkdir(exist_ok=True)

    if not ARQUIVO_ORIGINAL.is_file():
        raise FileNotFoundError(
            f"Arquivo de teste não encontrado: {ARQUIVO_ORIGINAL}"
        )


def gerar_chave():
    """Gera e salva uma chave Fernet exclusiva para o laboratório."""
    chave = Fernet.generate_key()
    ARQUIVO_CHAVE.write_bytes(chave)
    return chave


def criptografar_arquivo(chave):
    """Criptografa somente o arquivo fictício autorizado."""
    fernet = Fernet(chave)
    conteudo = ARQUIVO_ORIGINAL.read_bytes()

    conteudo_criptografado = fernet.encrypt(conteudo)
    ARQUIVO_CRIPTOGRAFADO.write_bytes(conteudo_criptografado)

    print("Arquivo de teste criptografado com sucesso.")


def descriptografar_arquivo(chave):
    """Recupera o conteúdo do arquivo de teste."""
    fernet = Fernet(chave)
    conteudo = ARQUIVO_CRIPTOGRAFADO.read_bytes()

    conteudo_original = fernet.decrypt(conteudo)
    ARQUIVO_DESCRIPTOGRAFADO.write_bytes(conteudo_original)

    print("Arquivo de teste recuperado com sucesso.")


def main():
    try:
        validar_ambiente()

        chave = gerar_chave()
        criptografar_arquivo(chave)
        descriptografar_arquivo(chave)

        print("\nSimulação concluída.")
        print(f"Resultados salvos em: {PASTA_RESULTADOS}")

    except Exception as erro:
        print(f"Erro durante a simulação: {erro}")


if __name__ == "__main__":
    main()
