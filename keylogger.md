# Keylogger simulado

Keyloggers registram entradas de teclado e podem expor credenciais, mensagens e outras informações. A captura não autorizada viola a privacidade. Em ataques reais, a coleta pode ocorrer em segundo plano e dados podem ser enviados para terceiros.

## Experimento

O script `scripts/eventos_simulados.py` usa cinco eventos predefinidos, sem ouvir o teclado. Ele grava somente esses dados fictícios em `results/eventos.txt` e verifica o conteúdo gerado.

O estudo de furtividade é conceitual: processos desconhecidos, permissões incomuns e atividades inesperadas podem indicar comprometimento. O envio por e-mail é descrito como possível canal de saída de informações; SMTP é um protocolo legítimo de correio eletrônico, mas pode ser abusado. Não há implementação de captura global, ocultação, persistência ou transmissão de dados.

## Reflexão

Monitoramento de endpoints, revisão de permissões, autenticação multifator e atenção a anexos suspeitos ajudam a reduzir riscos. MFA não elimina todos os riscos de um dispositivo comprometido.
