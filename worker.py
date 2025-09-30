#!/usr/bin/env python
import pika
import time

# Estabelecendo conexão com o RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))

channel = connection.channel()

# Garantindo que a fila 'task_queue' exista e seja durável
channel.queue_declare(queue='task_queue', durable=True)
print(' [*] Waiting for messages. To exit press CTRL+C')

# Função de callback para processar mensagens recebidas
def callback(ch, method, properties, body):
    print(f" [x] Received {body.decode()}")
    time.sleep(body.count(b'.'))
    print(" [x] Done")

    # Confirmando que a mensagem foi processada
    ch.basic_ack(delivery_tag=method.delivery_tag)

# Configurando o consumidor para processar uma mensagem por vez
channel.basic_qos(prefetch_count=1)

# Iniciando o consumo de mensagens da fila 'task_queue'
channel.basic_consume(queue='task_queue', on_message_callback=callback)

# Iniciando o loop de consumo
channel.start_consuming()