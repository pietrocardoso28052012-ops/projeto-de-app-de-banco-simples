from pathlib import Path
from datetime import datetime

#variaveis de data e tempo que serão utilizadas posteriormente
agora = datetime.now()
data = datetime.strftime(agora, '%d/%m/%Y')
horas = datetime.strftime(agora,'%H:%M')

#criação do arquivo que vai registrar as ações feitas anteriormente
arquivo = Path('registros.txt')
arquivo.touch(exist_ok=True)

#Funções
def deposito(valor,saldo):
    return saldo + valor
   

def sacar(valor_sacar,saldo):
    saldo = saldo - valor_sacar
    return saldo

#Sistema de entrada, pergunta inicial e caminhos para as funções

login = input('Digite seu email: ')
senha = input('Digite sua senha: ')
login_certo = ('admin123@gmail.com').lower()
senha_correta = ('admin123').lower()
if login == login_certo and senha == senha_correta:
    saldo = 300
    while True:
        inicio = int(input('O que você dezeja fazer?\n1 Depositar\n2 Sacar\n3 mostrar saldo\n4 mostrar histórico\n5 sair\n'))
        match inicio:
            case 1:
                valor = float(input('Quanto você quer depositar: '))
                saldo = deposito(valor,saldo)
                print(f'O valor depositado foi de {valor} e seu saldo atual é de {saldo}')
                
                #Anotando as modificações que ocorreram nas conta
                with open ('registros.txt','a',encoding='utf-8') as arquivo:
                    arquivo.write(f'No dia {data} as {horas} foi feito um deposito de {valor} e seu saldo atual é de {saldo}\n')
            case 2:
                valor_sacar = float(input('Quantos reais você quer sacar: '))
                saldo = sacar(valor_sacar,saldo)
                print(f'Você sacou {valor_sacar} reais e o seu saldo atual é de {saldo} ')
                
                #Anotando as modificações que ocorreram nas conta
                with open ('registros.txt','a',encoding='utf-8') as arquivo:
                    arquivo.write(f'No dia {data} as {horas} foi feito um saque de {valor_sacar} e seu saldo atual é de {saldo}\n')
            case 3:
                print(f'O seu saldo atual é de {saldo}')
            case 4:
                with open ('registros.txt','r',encoding='utf-8') as arquivo:
                    print(arquivo.read())
            case 5:
                break
            case _:
                print('opção inválida')

            
if senha!=senha_correta or login!=login_certo:
    print('login ou senha incorreta tente novamente ')

