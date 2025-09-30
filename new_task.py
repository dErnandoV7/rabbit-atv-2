#!/usr/bin/env python
import pika
import sys

# Estabelecendo conexão com o RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = connection.channel()

# Garantindo que a fila 'task_queue' exista e seja durável
channel.queue_declare(queue='task_queue', durable=True)

# Mensagem a ser enviada
message = ' '.join(sys.argv[1:]) or "Hello World!"

# Publicando a mensagem na fila 'task_queue' com durabilidade
channel.basic_publish(
    exchange='',
    routing_key='task_queue',
    body=message,
    # Tornando a mensagem persistente
    properties=pika.BasicProperties(delivery_mode=pika.DeliveryMode.Persistent)
)

print(f" [x] Sent {message}")

# Fechando a conexão
connection.close()