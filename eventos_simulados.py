"""Modelo de registro de eventos fictícios, sem acesso ao teclado ou à rede."""
from pathlib import Path


def demonstrar():
    eventos = ['[A]', '[B]', '[ESPACO]', '[C]', '[ENTER]']
    destino = Path(__file__).resolve().parents[1] / 'results' / 'eventos.txt'
    destino.write_text('EVENTOS SINTETICOS\n' + '\n'.join(eventos) + '\n', encoding='utf-8')
    assert destino.read_text(encoding='utf-8').splitlines()[1:] == eventos
    print(f'Eventos fictícios registrados: {len(eventos)}')
    print('Verificação de registro: OK')
    print('Nenhum teclado monitorado; nenhum e-mail enviado.')


if __name__ == '__main__':
    demonstrar()
