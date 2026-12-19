
# Laboratório de Auditoria de Autenticação
### Kali Linux | Metasploitable 2 | Medusa | DVWA

## Sobre o projeto

Projeto prático desenvolvido como parte dos estudos
de Cibersegurança, com o objetivo de compreender
vulnerabilidades relacionadas à autenticação.

O laboratório utiliza máquinas virtuais isoladas
para simular cenários controlados de auditoria.

## Objetivos

- Compreender ataques de força bruta.
- Conhecer a ferramenta Medusa.
- Analisar autenticação em serviços FTP.
- Estudar autenticação em aplicações web.
- Realizar reconhecimento e enumeração SMB.
- Identificar riscos e propor medidas de mitigação.

## Ambiente

| Componente | Configuração |
|---|---|
| Sistema de testes | Kali Linux |
| Alvo | Metasploitable 2 |
| Virtualização | VirtualBox |
| Rede | Host-Only |
| IP do alvo | 192.168.56.101 |

## Cenários desenvolvidos

### 1. FTP — Força bruta

Ferramentas:
- Nmap
- Medusa
- Cliente FTP

Resultados:
- Serviço vsFTPd 2.3.4 identificado.
- Login anônimo permitido.
- Credencial msfadmin identificada pelo Medusa.
- Autenticação manual confirmada.
- Diretório pessoal acessível via FTP.

Documentação: `docs/03-ftp.md`

### 2. Web — DVWA

Ferramentas:
- Firefox Developer Tools
- Python
- Requests

Resultados:
- DVWA identificado e acessado.
- Nível de segurança Low.
- Requisição GET analisada.
- Parâmetros username e password identificados.
- Automação controlada implementada.
- Respostas de sucesso e falha identificadas.

Script: `scripts/dvwa_brute.py`

### 3. SMB — Enumeração

Ferramentas:
- Nmap
- enum4linux
- smbclient

Resultados:
- Portas 139 e 445 identificadas.
- Samba 3.0.20 identificado.
- Sessão anônima permitida.
- Compartilhamentos enumerados.
- Diversas contas enumeradas por meio do enum4linux.
- Autenticação SMB com msfadmin validada.

Documentação: `docs/05-smb.md`

### 4. SMB — Password Spraying

Status: Pendente.

A etapa de password spraying ainda precisa ser
estudada e documentada separadamente.

## Estrutura do projeto

```text
medusa-lab/
├── README.md
├── docs/
├── scripts/
├── wordlists/
└── images/
```

## Mitigações estudadas

- Utilização de senhas fortes e exclusivas.
- Desabilitação de autenticação anônima desnecessária.
- Restrição de permissões em compartilhamentos.
- Controle de tentativas de autenticação.
- Monitoramento de logs.
- Atualização de serviços vulneráveis.
- Utilização de HTTPS e protocolos seguros.

## Aviso

Este projeto possui finalidade exclusivamente
educacional.

Todos os testes foram realizados em ambiente
virtualizado próprio e isolado.

Não utilize as técnicas descritas contra sistemas
sem autorização explícita.

## Autor

Projeto desenvolvido para fins de estudo
em Cibersegurança.
