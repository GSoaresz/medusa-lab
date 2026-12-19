
# 03 - Auditoria FTP

## 1. Ambiente

- Alvo: Metasploitable 2
- IP: 192.168.56.101
- Serviço: FTP
- Servidor: vsFTPd 2.3.4
- Ferramentas: Nmap, Medusa e cliente FTP

## 2. Reconhecimento

Comando utilizado:

nmap -sV -sC -p 21,80,139,445 192.168.56.101

Resultado:
- Porta 21/tcp aberta.
- Serviço FTP identificado.
- Versão vsFTPd 2.3.4.
- Login anônimo permitido.

## 3. Identificação de acesso anônimo

O script ftp-anon do Nmap identificou que
o servidor permite autenticação anônima.

Resultado observado:
Anonymous FTP login allowed.

Esse comportamento representa risco quando
o acesso público não é necessário.

## 4. Teste automatizado com Medusa

A wordlist utilizada continha seis candidatos.

O Medusa encontrou a credencial correta
na terceira tentativa e interrompeu a execução
devido ao parâmetro -f.

Versão: Medusa 2.3

Comando utilizado:

medusa -h 192.168.56.101 \
-u msfadmin \
-P "$HOME/medusa-lab/wordlists/ftp-lab.txt" \
-M ftp -t 1 -f

Resultado:

ACCOUNT FOUND:
Host: 192.168.56.101
User: msfadmin
Password: msfadmin
SUCCESS

## 5. Validação manual

A autenticação foi confirmada utilizando
o cliente FTP:

ftp 192.168.56.101

Credenciais utilizadas:
- Usuário: msfadmin
- Senha: msfadmin

Resposta:
230 Login successful.

## 6. Inspeção do diretório

Comandos:
- pwd
- ls -la

Diretório identificado:
/home/msfadmin

Foram encontrados arquivos e diretórios
do usuário, incluindo .ssh, .mysql_history
e vulnerable.

## 7. Conclusão

O teste demonstrou:
- Permissão de login anônimo.
- Uso de credencial previsível.
- Autenticação automatizada bem-sucedida.
- Exposição de conteúdo do diretório pessoal.

## 8. Mitigações

- Desabilitar FTP anônimo quando desnecessário.
- Utilizar senhas fortes e exclusivas.
- Preferir SFTP ou FTPS.
- Restringir permissões dos diretórios.
- Monitorar tentativas de autenticação.
