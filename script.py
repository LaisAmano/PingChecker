# importa as bibliotecas 
import subprocess
import platform
import csv
from datetime import datetime

# variavel
nome_arquivo = 'historico_hosts.csv'

# função para verificar host
def verificar_host(host):
    """Retorna True se o host responder ao ping, False caso o contrário."""
    sistema = platform.system().lower()
    parametro_contagem = '-n' if sistema == 'windows' else '-c'

    comando = ['ping', parametro_contagem, '1', host]
    resultado = subprocess.run(comando, capture_output=True, text=True)

    return resultado.returncode == 0  

hosts = ['google.com', 'localhost', 'alura.com.br']

with open(nome_arquivo, mode='a', newline='', encoding='utf-8') as arquivo:
    escritor = csv.writer(arquivo)

    for host in hosts:
        online = verificar_host(host)
        status = 'ONLINE' if online else 'OFFLINE'
        data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f'{data_hora} | {host} está {status}')
        escritor.writerow([data_hora, host, status])