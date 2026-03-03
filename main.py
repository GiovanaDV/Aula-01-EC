import paho.mqtt.client as mqtt

def ao_conectar(client, userdata, flags, rc):
    print(f"Conectado com o código {str(rc)}")

def ao_receber(client, userdata, msg):
    print(f"{msg.topic} --- {str(msg.payload)}")

cliente = mqtt.Client()
cliente.on_connect = ao_conectar
cliente.on_message = ao_receber

cliente.connect("broker.hivemq.com", 1883, 60)
cliente.subscribe("")

cliente.loop_start()
while True:
    cliente.publish("turma/F", input("Insira a mensagem: "))
cliente.loop_finish()