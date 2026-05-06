# python-chat-distributed-systems

Servidor e cliente de chat TCP em Python, com suporte a múltiplos clientes simultâneos via threads.

## Arquivos

- `servidor.py` — Servidor multithread que aceita múltiplos clientes e faz broadcast das mensagens para todos.
- `cliente.py` — Cliente TCP que conecta ao servidor e envia/recebe mensagens em tempo real.

## Como usar

### Servidor
```bash
python3 servidor.py
```

### Cliente (em outro terminal)
```bash
python3 cliente.py
```

### Comandos do servidor
- `-q` — Encerra o servidor
- `-conn` — Lista clientes conectados

### Comando do cliente
- `-q` — Desconecta do servidor

## Requisitos

- Python 3.x
- Sem dependências externas

## Contribuidores

Veja [CONTRIBUTORS.md](CONTRIBUTORS.md)
