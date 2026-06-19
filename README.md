# PingChecker

Um script Python para monitorar a disponibilidade de hosts através de ping e registrar o histórico em arquivo CSV.

## Descrição

O PingChecker é uma ferramenta simples e eficiente que verifica periodicamente o status de conectividade de múltiplos hosts (Google, Localhost, Alura, etc.), registrando os resultados com timestamp em um arquivo CSV para análise histórica.

## Funcionalidades

- Verificação de ping para múltiplos hosts
- Registro automático em arquivo CSV com data e hora
- Compatibilidade com Windows e Linux/macOS
- Status de conectividade (ONLINE/OFFLINE)
- Histórico persistente de monitoramento

## Estrutura do Projeto

```
PingChecker/
├── script.py                 # Script principal
├── historico_hosts.csv       # Arquivo de histórico (gerado automaticamente)
└── README.md                 # Este arquivo
```

## Como Usar

### Pré-requisitos

- Python 3.6+
- Acesso às ferramentas `ping` do sistema operacional

### Instalação

1. Clone ou baixe o repositório:
```bash
git clone <seu-repositorio>
cd PingChecker
```

2. Não há dependências externas a instalar além da biblioteca padrão do Python

### Execução

Execute o script diretamente:

```bash
python script.py
```

O script irá:
1. Verificar o status de cada host configurado
2. Exibir o resultado no console
3. Registrar os dados no arquivo `historico_hosts.csv`

### Exemplo de Saída

```
2026-06-16 18:59:58 | google.com está ONLINE
2026-06-16 18:59:58 | localhost está ONLINE
2026-06-16 18:59:58 | alura.com.br está ONLINE
```

## Formato do CSV

O arquivo `historico_hosts.csv` contém as seguintes colunas:

| Data/Hora | Host | Status |
|-----------|------|--------|
| 2026-06-16 18:59:58 | google.com | ONLINE |
| 2026-06-16 18:59:58 | localhost | ONLINE |
| 2026-06-16 18:59:58 | alura.com.br | ONLINE |

## Personalização

Para monitorar outros hosts, edite a lista de hosts no `script.py`:

```python
hosts = ['google.com', 'localhost', 'alura.com.br']
```

Adicione ou remova hosts conforme necessário.

## Dicas de Uso

- **Agendar Execução:** Use `cron` (Linux/macOS) ou `Task Scheduler` (Windows) para executar o script em intervalos regulares
- **Análise de Dados:** Abra o CSV em ferramentas como Excel ou pandas para análise de disponibilidade
- **Backup:** Faça backups regulares do arquivo CSV para preservar o histórico

## Compatibilidade

- Windows 10+
- Linux (Ubuntu, Debian, etc.)
- macOS

## Licença

Este projeto é de código aberto e pode ser usado livremente.

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir melhorias
- Enviar pull requests
