# Linux Fundamentals

Status: em andamento.

Notas e laboratórios práticos do módulo Linux Fundamentals da formação em DevOps da DIO, praticados em Ubuntu Server (VirtualBox) e WSL.

## Prática anterior relacionada

Antes deste módulo, já havia praticado administração e acesso remoto em Linux:

- **WSL**: Linux no terminal do Windows com `wsl --install`, incluindo resolução de erro de kernel
- **Ubuntu Server no VirtualBox**: instalação e configuração do OpenSSH, rede em modo bridge, identificação do IP local com `ip a` e conexão via PuTTY na porta 22
- **SSH Linux para Linux**: autenticação por chave privada e ajuste de permissões com `chmod 600`
- **Troubleshooting**: erro 404 ao instalar o SSH resolvido com `sudo apt update`
- **AWS EC2**: instância Ubuntu acessada via SSH — ver [`../aws-ec2/`](../aws-ec2/)

Laboratório completo: https://github.com/wcarolf/laboratorio-acesso-remoto-linux-aws

## Tópicos em estudo

- Filtrando a exibição de arquivos
- Localizando arquivos
- Criando diretórios
- Excluindo arquivos e diretórios
- Obtendo ajuda (`man`, `--help`)
- Executando tarefas administrativas como root (`sudo`)
- Logando como usuário root
- Liberando acesso remoto do usuário root (SSH)
- Trabalhando com arquivos de texto
- Histórico de comandos (`history`)

## Comandos praticados

### Manipulando arquivos — listagem e curingas (dezembro de 2026)

- `ls | more` — para quando o terminal não tem barra de rolagem: a listagem é exibida por páginas; para sair, Ctrl+C
- Ctrl+L — apaga as mensagens para limpar o terminal
- Tab — usar o `ls` com alguma inicial + Tab para ele completar (só completa se existe); `ls p` + Tab duas vezes dá várias opções
- `ls p*` — arquivos e diretórios; a vantagem do asterisco é que ele lista o conteúdo dos diretórios e lá dentro mostra os arquivos
- `ls [mg]*` — colchetes significam "um caractere dentre esses": lista o que começa com m ou g (sem vírgula dentro dos colchetes)
- `ls [^mg]*` — o `^` logo após o `[` nega: lista tudo que não começa com m nem g
- `cd ~` — vai para o diretório do usuário
- `touch` — cria arquivos
- `ls nomedoarquivo*` — para encontrar o arquivo criado
- `ls nomedoarquivo[123]*` — encontra vários arquivos numerados de uma vez
- `ls nomedoarquivo[1-3]*` — mesma coisa usando faixa de números

### Evidências da prática

- Listagem do diretório `/etc`: [ls no /etc](https://wcarolf.github.io/devops-labs/)
- Verificando arquivo existente e inexistente (`ls passwd`, `ls teste`): [ls passwd e teste](https://wcarolf.github.io/devops-labs/)
- Filtrando por letra inicial (`ls t`): [ls t](https://wcarolf.github.io/devops-labs/)
- Tab duas vezes listando 172 possibilidades: [tab possibilities](https://wcarolf.github.io/devops-labs/)
- Navegação com `cd`, `pwd`, `cd ~` e criação de arquivo com `touch arquivo1.txt`: [touch](https://wcarolf.github.io/devops-labs/)

_Atualizado conforme avanço nas aulas._

## Caminho relativo e absoluto

- `cd home`: procura `home` dentro da pasta atual (relativo). Em `/etc`, deu erro.
- `cd /home`: começa na raiz `/` (absoluto) e funciona de qualquer pasta.
