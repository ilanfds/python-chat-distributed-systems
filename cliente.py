import socket
import sys
from sys import stdin
import select

IP_SERVIDOR = '0.0.0.0'
PORTA_SERVIDOR = 12123
sock = None

def iniciaCliente():
    global sock
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
        sock.connect((IP_SERVIDOR, PORTA_SERVIDOR))
    except Exception as e:
        print(f"Erro ao conectar no chat: {e}")

def atendeRequisicoes():
    mensagem_nova = sock.recv(4096).decode('utf-8')
    print(mensagem_nova)

def main():
    '''Inicializa e implementa o loop principal (infinito) do servidor'''
    iniciaCliente()
    print("Conectado ao chat...")
    while True:
        #espera por qualquer entrada de interesse
        leitura, escrita, excecao = select.select([sock,stdin], [], [])
        #tratar todas as entradas prontas
        for pronto in leitura:
            if pronto == sock:  #mensagem nova no chat
                atendeRequisicoes()

            elif pronto == sys.stdin: #mensagem nova partindo do cliente
                mensagem = input().strip()
                if mensagem.lower() == '-q':             
                    sock.sendall(f"".encode('utf-8'))
                    sys.exit()
                else:
                    sock.sendall(f"{mensagem}".encode('utf-8'))


if __name__ == "__main__":
    main()