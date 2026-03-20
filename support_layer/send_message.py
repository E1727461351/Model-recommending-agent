#发送json消息到指定的MQTT主题
import json
import paho.mqtt.client as mqtt

def send_message(broker, port, topic, message):#(broker为MQTT代理地址,port为端口号,topic为主题,message为要发送的消息,messsage必须为json格式)
    try:
        client = mqtt.Client()
        client.connect(broker, port, 60)
        payload = json.dumps(message)
        client.publish(topic, payload)
        client.disconnect()
        print(f"Message sent to topic '{topic}': {payload}")
    except Exception as e:
        print(f"Error sending message: {e}")
