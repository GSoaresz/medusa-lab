
# 04 - Auditoria Web com DVWA

## 1. Ambiente

- Alvo: Metasploitable 2
- IP: 192.168.56.101
- Aplicação: Damn Vulnerable Web Application
- Nível de segurança: Low
- Ferramentas: Firefox, Python e Requests

## 2. Identificação da aplicação

Comando utilizado:

curl -I http://192.168.56.101/dvwa/

Resultado:
HTTP/1.1 302 Found

Redirecionamento identificado para:
login.php

O acesso à aplicação foi confirmado
pelo navegador.

## 3. Autenticação manual

Credenciais padrão utilizadas:
- Usuário: admin
- Senha: password

Acesso confirmado.

## 4. Análise do formulário

Módulo utilizado:
Brute Force

Método HTTP:
GET

Endpoint:
/dvwa/vulnerabilities/brute/

Parâmetros identificados:
- username
- password
- Login

O formulário utiliza parâmetros na URL
para enviar as credenciais.

## 5. Testes manuais

Senha incorreta:
- Resposta: senha errada.

Senha correta:
- Usuário: admin
- Senha: password
- Resposta: Welcome to the password protected area admin.

## 6. Automação com Python

Biblioteca utilizada:
Requests

Script:
scripts/dvwa_brute.py

O script:
- Mantém a sessão HTTP.
- Envia requisições GET.
- Testa um conjunto pequeno de senhas.
- Analisa o HTML retornado.
- Identifica respostas de sucesso e falha.

Resultado observado:
- senha_errada: FAILED
- teste123: FAILED
- password: SUCCESS

## 7. Conclusão

O cenário demonstrou como uma aplicação web
pode receber tentativas automatizadas de
autenticação e como a resposta HTML pode
ser utilizada para identificar um login válido.

Observação:
O uso do método GET faz com que os parâmetros
de autenticação sejam enviados na URL, podendo
ficar expostos em históricos e registros HTTP.

## 8. Mitigações

- Implementar limitação de tentativas.
- Adotar bloqueio temporário progressivo.
- Utilizar autenticação multifator.
- Registrar e monitorar tentativas suspeitas.
- Utilizar HTTPS.
- Não enviar credenciais por parâmetros GET.
