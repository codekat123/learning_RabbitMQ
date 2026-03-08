import pika



connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

# create a channel
channel = connection.channel()

# declare a exchange
channel.exchange_declare(
    exchange='Orders',
    exchange_type='direct',
    durable=True
)

# create queues
channel.queue_declare(queue='order_completed',durable=True)
channel.queue_declare(queue='order_shipped',durable=True)
channel.queue_declare(queue='order_cancelled',durable=True)





# bind queues to exchange

channel.queue_bind(exchange='Orders',queue='order_completed',routing_key='completed')
channel.queue_bind(exchange='Orders',queue='order_shipped',routing_key='shipped')
channel.queue_bind(exchange='Orders',queue='order_cancelled',routing_key='cancelled')


print(' all queues are binded to exchange')



channel.basic_publish(
    exchange='Orders',
    routing_key='completed',
    body='Order #1234 has been completed'
)