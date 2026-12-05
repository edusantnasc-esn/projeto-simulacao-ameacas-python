# Laboratório de Simulação de Ameaças em Python

## Sobre o projeto

Este projeto apresenta um laboratório educacional desenvolvido em Python para demonstrar, de forma controlada, conceitos relacionados a ameaças cibernéticas.

O laboratório possui dois módulos independentes: simulação de ransomware e simulação de keylogger.

## Objetivos

- Compreender conceitos básicos de criptografia e descriptografia.
- Demonstrar a recuperação de arquivos utilizando uma chave criptográfica.
- Simular o registro voluntário de texto informado pelo usuário.
- Praticar desenvolvimento, execução e validação de scripts Python.
- Documentar testes e evidências técnicas.

## Módulos desenvolvidos

### 1. Simulador de Ransomware

Utiliza a biblioteca Fernet, da biblioteca `cryptography`, para criptografar e recuperar um arquivo fictício criado exclusivamente para o laboratório.

A execução demonstra o processo de criptografia e posterior descriptografia.

### 2. Simulador Educacional de Keylogger

Demonstra o registro de texto digitado voluntariamente pelo usuário no próprio programa.

Não realiza captura de teclado do sistema operacional, monitoramento oculto ou coleta de informações externas.

## Tecnologias utilizadas

- Python 3.14.9
- Visual Studio Code
- Biblioteca Cryptography
- Windows 11
- GitHub

## Estrutura do projeto

- `ransomware/` – código e arquivos de teste do simulador de ransomware.
- `keylogger/` – código e resultados do simulador educacional de keylogger.
- `documentos/` – escopo, plano de testes e aprendizados.
- `evidencias/` – capturas de tela dos códigos e testes.
- `requirements.txt` – dependências do projeto.
- `.gitignore` – arquivos e conteúdos ignorados pelo Git.

## Instalação

Instale o Python e as dependências necessárias:

```bash
py -m pip install -r requirements.txt
```

## Execução

Para executar o simulador de ransomware:

```bash
py ransomware/ransomware.py
```

Para executar o simulador educacional de keylogger:

```bash
py keylogger/keylogger.py
```

## Segurança e limitações

Este projeto possui finalidade exclusivamente educacional.

- A criptografia é limitada ao arquivo fictício de teste.
- A chave criptográfica deve ser mantida em ambiente local e não publicada.
- O simulador de keylogger registra somente texto informado voluntariamente.
- Não há captura oculta de teclas, persistência, propagação ou exfiltração de dados.
- Não utilizar os scripts em arquivos ou sistemas de terceiros.

## Documentação e evidências

Os documentos complementares estão na pasta `documentos/`:

- Escopo e segurança.
- Plano de testes.
- Aprendizados.

As evidências de execução estão organizadas na pasta `evidencias/`.

## Status

Projeto desenvolvido e submetido a testes funcionais em ambiente controlado.

## Finalidade profissional

Projeto prático de estudo para desenvolvimento de conhecimentos em Python, criptografia, segurança da informação, documentação técnica e análise de ameaças cibernéticas.
