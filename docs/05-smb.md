
# 05 - Auditoria SMB

## Ambiente
- Alvo: Metasploitable 2
- IP: 192.168.56.101
- Serviço: Samba 3.0.20-Debian
- Portas: 139/tcp e 445/tcp

## 1. Reconhecimento

Ferramenta: Nmap

Scripts:
- smb-os-discovery
- smb-enum-shares

Resultado:
- Sistema identificado como Unix.
- Samba 3.0.20-Debian.
- Hostname: metasploitable.
- Workgroup: WORKGROUP.

## 2. Compartilhamentos

Foram identificados:
- ADMIN$
- IPC$
- tmp
- opt
- print$

O compartilhamento tmp apresentou acesso
anônimo de leitura e escrita no resultado
do Nmap.

## 3. Enumeração de usuários

Ferramenta: enum4linux

Comando:
enum4linux -U 192.168.56.101

Resultado:
- Sessão anônima permitida.
- Diversas contas enumeradas.
- Usuários como msfadmin, user, root,
  postgres e www-data foram identificados.

## 4. Autenticação

Ferramenta: smbclient

Comandos:
- smbclient -L //192.168.56.101 -N
- smbclient -L //192.168.56.101 -U msfadmin

Resultados:
- Listagem anônima bem-sucedida.
- Autenticação com msfadmin bem-sucedida.
- Compartilhamento msfadmin identificado
  após autenticação.

## 5. Recomendações

- Desabilitar enumeração anônima.
- Restringir compartilhamentos guest.
- Remover permissões de escrita desnecessárias.
- Restringir acesso às portas 139 e 445.
- Atualizar o Samba.
- Monitorar tentativas de autenticação.
