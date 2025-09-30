# RabbitMQ - Atividade 2

Exemplo de trabalho distribuído com RabbitMQ usando Python.

## O que faz

- `new_task.py`: Envia mensagens para uma fila de trabalho durável
- `worker.py`: Recebe e processa mensagens da fila com confirmação de entrega
- `requirements.tx`: Lista a dependência `pika`

## Como usar

1. **Instalar RabbitMQ**

2. **Instalar dependências**:
   ```cmd
   python -m pip install pika --upgrade
   ```

   ```cmd
   # Terminal 1:
   python worker.py
   
   # Terminal 2: 
   python worker.py
   
   # Terminal 3:
   python new_task.py First message.
   python new_task.py Second message..
   python new_task.py Third message...
   python new_task.py Fourth message....
   python new_task.py Fifth message.....
   ```

## Resultado

Os `worker.py` ficam aguardando mensagens e quando você envia várias mensagens com o `new_task.py`, elas são distribuídas entre os workers disponíveis.

**Terminal 1:**
```
[*] Waiting for messages. To exit press CTRL+C
[x] Received First message.
[x] Done
[x] Received Third message...
[x] Done
[x] Received Fifth message.....
[x] Done
```

**Terminal 2:**
```
[*] Waiting for messages. To exit press CTRL+C
[x] Received Second message..
[x] Done
[x] Received Fourth message....
[x] Done
```

**Terminal 3:**
```
[x] Sent First message.
[x] Sent Second message..
[x] Sent Third message...
[x] Sent Fourth message....
[x] Sent Fifth message.....
```
