import pika



connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)


channel = connection.channel()



def callback(ch,method,properties,body):
    print(f"Received message: {body} from queue: {method.routing_key}")



channel.basic_consume(queue='order_completed',on_message_callback=callback,auto_ack=True)
channel.basic_consume(queue='order_shipped',on_message_callback=callback,auto_ack=True)
channel.basic_consume(queue='order_cancelled',on_message_callback=callback,auto_ack=True)

print('Waiting for messages. To exit press CTRL+C')
channel.start_consuming()