# Ransomware simulado

Ransomware é uma ameaça que pode impedir o acesso a dados e exigir pagamento. Alguns incidentes também envolvem roubo de informações. Vetores comuns incluem phishing, serviços expostos e softwares desatualizados.

## Experimento

O script `scripts/criptografia.py` demonstra o conceito criptográfico com uma mensagem fixa em memória. A biblioteca Fernet gera uma chave temporária, produz um token autenticado e recupera a mensagem com a mesma chave. A comparação com a mensagem original verifica a recuperação. O arquivo `exemplos/dados_teste.txt` ilustra dados de teste e permanece intacto. O aviso fictício em `exemplos/aviso_simulado.txt` explica o conceito de resgate sem exigir pagamento.

Não há busca, alteração, exclusão ou criptografia de arquivos do computador. A chave não é persistida e o token muda a cada execução.

## Reflexão

A criptografia em si é legítima; o uso não autorizado para impedir acesso é que caracteriza a ameaça. Backups isolados, restauração testada, atualização de sistemas e controle de privilégios reduzem impactos. Alterações anormais em muitos arquivos podem indicar um incidente.
