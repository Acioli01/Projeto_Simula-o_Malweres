"""Demonstração de criptografia de uma mensagem fixa, somente em memória."""
from cryptography.fernet import Fernet


def demonstrar():
    mensagem = b'Dados ficticios para estudo da DIO.'
    cifra = Fernet(Fernet.generate_key())
    token = cifra.encrypt(mensagem)
    recuperada = cifra.decrypt(token)
    assert recuperada == mensagem
    assert token != mensagem
    print('Mensagem original:', mensagem.decode())
    print('Mensagem cifrada (token gerado nesta execução):', token.decode())
    print('Mensagem recuperada:', recuperada.decode())
    print('Teste de integridade: OK')


if __name__ == '__main__':
    demonstrar()
