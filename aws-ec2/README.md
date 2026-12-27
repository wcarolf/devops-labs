# AWS EC2 — Ubuntu Server via SSH

Laboratório prático de computação em nuvem: criação de uma instância Amazon EC2 com Ubuntu e acesso remoto via SSH.

## O que foi feito

- Criação de instância EC2 com Ubuntu na AWS
- Conversão da chave privada `.pem` para `.ppk` com o PuTTYgen
- Conexão via PuTTY usando o IPv4 público da instância, na porta 22 (SSH)
- Validação do acesso remoto ao servidor Linux em nuvem

## Conceitos envolvidos

- Computação em nuvem e modelo IaaS
- Máquinas virtuais e instâncias EC2
- Autenticação SSH com chave privada
- Endereçamento IPv4 público e portas de rede

## Repositório relacionado

O laboratório completo, incluindo WSL e Ubuntu Server no VirtualBox com OpenSSH, está documentado em:
https://github.com/wcarolf/laboratorio-acesso-remoto-linux-aws

## Depois do teste

Desativei e excluí a instância EC2 depois de testar.
