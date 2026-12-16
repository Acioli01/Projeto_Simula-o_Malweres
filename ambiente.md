# Preparação do ambiente

1. Instalar Python 3 e abrir a pasta do projeto em um terminal.
2. Criar um ambiente virtual: `python -m venv .venv`.
3. Ativar no PowerShell: `.venv\Scripts\Activate.ps1`. No Linux: `source .venv/bin/activate`.
4. Instalar a dependência: `python -m pip install -r requirements.txt`.
5. Executar `python scripts/criptografia.py` e `python scripts/eventos_simulados.py`.
6. Conferir o resultado no terminal e em `results/eventos.txt`.

Uma VM com snapshot e sem acesso a dados pessoais é recomendada para estudos de segurança. Os scripts fornecidos não exigem privilégios administrativos, não monitoram dispositivos e não realizam conexões de rede. A instalação da dependência pode exigir internet.
