#servidor de echo: lado servidor
#com finalizacao do lado do servidor
#com multiprocesso
import socket
import select
import sys
import threading

# define a localizacao do servidor
HOST = '0.0.0.0'  # vazio indica que podera receber requisicoes a partir de qq interface de rede da maquina
PORT = 12123  # porta de acesso

# define a lista de I/O de interesse (jah inclui a entrada padrao)
entradas = [sys.stdin]
# armazena historico de conexoes
conexoes = {}


def iniciaServidor():
	'''Cria um socket de servidor e o coloca em modo de espera por conexoes
	Saida: o socket criado'''
	# cria o socket
	sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Internet( IPv4 + TCP)

	# vincula a localizacao do servidor
	sock.bind((HOST, PORT))

	# coloca-se em modo de espera por conexoes
	sock.listen(5)

	# configura o socket para o modo nao-bloqueante
	sock.setblocking(False)

	# inclui o socket principal na lista de entradas de interesse
	entradas.append(sock)

	return sock


def aceitaConexao(sock):
	'''Aceita o pedido de conexao de um cliente
	Entrada: o socket do servidor
	Saida: o novo socket da conexao e o endereco do cliente'''

	# estabelece conexao com o proximo cliente
	clisock, endr = sock.accept()

	# registra a nova conexao
	conexoes[clisock] = endr

	return clisock, endr


def atendeRequisicoes(clisock, endr):
	'''Recebe mensagens e as envia de volta para o cliente (ate o cliente finalizar)
	Entrada: socket da conexao e endereco do cliente
	Saida:'''
	while True:
		# recebe dados do cliente
		nova_mensagem = clisock.recv(4096)

		# quando o cliente manda uma mensagem vazia, ele sai do chat, e encerra a conexao
		if nova_mensagem == b'':
			print(str(endr) + ': saiu do servidor')
			clisock.close()  # encerra a conexao com o cliente
			break

		mensagem = str(endr) + ': ' + nova_mensagem.decode('utf-8')
		# loga a mensagem na tela do servidor
		print(mensagem)

		# manda os dados para todos os clientes
		for s in conexoes.keys():
			print("Enviando para: " + str(conexoes[s]))
			try:
				s.sendall(mensagem.encode('utf-8'))
			except Exception:
				# ignora erros de envio (cliente pode ter sido desconectado)
				pass


def main():
	'''Inicializa e implementa o loop principal (infinito) do servidor'''
	clientes = []  # armazena os processos criados para fazer join
	serv_sock = iniciaServidor()
	print("Pronto para receber conexoes...")
	while True:
		# espera por qualquer entrada de interesse
		leitura, escrita, excecao = select.select(entradas, [], [])
		# tratar todas as entradas prontas
		for pronto in leitura:
			if pronto == serv_sock:  # pedido novo de conexao
				clisock, endr = aceitaConexao(serv_sock)
				print('Conectado com: ', endr)
				# cria novo processo para atender o cliente
				cliente = threading.Thread(target=atendeRequisicoes, args=(clisock, endr))
				cliente.start()
				clientes.append(cliente)  # armazena a referencia da thread para usar com join()
			elif pronto == sys.stdin:  # entrada padrao
				cmd = input()
				if cmd == '-q':  # solicitacao de finalizacao do servidor
					for c in clientes:  # aguarda todos os processos terminarem
						c.join()
					serv_sock.close()
					sys.exit()
				elif cmd == '-conn':  # outro exemplo de comando para o servidor
					print(str(list(conexoes.values())))


main()