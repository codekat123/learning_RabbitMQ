import pika



connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

# create a channel
channel = connection.channel()



channel.exchange_declare(
    exchange='Order2',
    exchange_type='topic',
    durable=True
)

# routing keys
routing_keys = [
    'order.save.done',
    'order.save.cancelled',
    'order.save.email',
    'order.save.sms',
    'order.save.push.notification',
]

for rk in routing_keys:
    message = f'Message from {rk}'

    channel.basic_publish(
        exchange='Order2',
        routing_key=rk,
        body=message
    )
    print(f'Sent message: {message} with routing key: {rk}')
