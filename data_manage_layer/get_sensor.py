#接收来自端设备上传的传感器数据，并保存在本地对应的文件以及数据库中，后续应该将数据存入数据库
#数据传输采用mqtt协议，数据压缩采用zlib，编码采用base64
#数据格式为numpy数组，传输前进行压缩和编码，传输后进行解码和解压缩
import paho.mqtt.client as mqtt
import json
import numpy as np
import time
import configparser

import base64
import zlib
from database_operate import DatabaseOperate
from utils import logger

# 创建节点的MAC地址映射表
config = configparser.ConfigParser()
config.read('config/config.ini')
mac_dict=config.get('mac_dict','dict')
#将字符串转换为字典
mac_dict=eval(mac_dict)
print(mac_dict,type(mac_dict))
device_info='['+'Cloud'+']'

def process_receive_message(message):#处理接收到的端节点数据，输入为接收的mqtt消息，输出为解压后的传感器数据
    #消息保存为json文件，并以json格式读取文件内容
    with open('./jsons/receive.json', 'w') as f:
        json.dump(message.payload.decode(), f,  ensure_ascii=False,indent=4)
    with open('./jsons/receive.json', 'r') as f:
        data = json.load(f)
        data = data.replace("'", '"')
        data=json.loads(data)
        data_msg=data['mac']
        compressed_data = data['data']
        data_label=data['data_label']
        data_section=data['chunk_index']
        data_type=data['dtype']
        data_shape=data['shape']
        data_num=mac_dict[data_msg]


    #文件保存到数据库
    db = DatabaseOperate(host='localhost', user='root', password='password', database='znzz')
    db.insert_sensor_data(table_name='end'+str(data_num)+'_sensor',mac=data_msg,label=data_label,section=data_section,data=compressed_data)
    db.close()
    woqu_host='111.0.75.198'
    woqu_port='48132'
    woqu_user='znzz'
    woqu_pwd='Password123!'
    woqu_db='znzz'
    db_woqu = DatabaseOperate(host=woqu_host, port=woqu_port,user=woqu_user, password=woqu_pwd, database=woqu_db)
    db_woqu.insert_sensor_data(table_name='end'+str(data_num)+'_sensor',mac=data_msg,label=data_label,section=data_section,data=compressed_data)
    db_woqu.close()

    #将compressed_data存储到./data/下的对于节点的.txt文件中
    with open(f'./data/end{mac_dict[data_msg]}.txt', 'a') as f:
        f.write(str(compressed_data))
        f.write('\n')  # 添加换行符以分隔数据
        f.write('\n')  # 添加换行符以分隔数据
    logger.info(device_info+":端节点["+data_msg+"]数据已保存到文件中")
    if str(data_section)=='7':
        mac = data_msg
        print(f"MAC: {mac}")
        
        message = {
            'end_num': 1,
            'mac': mac,
            'type': 'message',
            'plc_data': '123456'
        }
        message = json.dumps(message, ensure_ascii=False)
        config = configparser.ConfigParser()
        config.read('config/config.ini')
        MQTT_BROKER = config.get('MQTT', 'BROKER')
        MQTT_PORT = config.getint('MQTT', 'PORT')
        MQTT_TOPIC_CLOUD= config.get('MQTT', 'TOPIC_CLOUD')
        client = mqtt.Client()
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        client.loop_start()
        client.publish(MQTT_TOPIC_CLOUD,message)
        client.loop_stop()
        client.disconnect()
    return compressed_data

def on_message(client, userdata, msg):#回调函数
    process_receive_message(msg)

def start_recive_sensor():# 主程序逻辑封装为函数
    # 读取配置文件
    config = configparser.ConfigParser()
    config.read('config/config.ini')

    MQTT_BROKER = config.get('MQTT', 'BROKER')
    MQTT_PORT = config.getint('MQTT', 'PORT')
    MQTT_TOPIC_END= config.get('MQTT', 'TOPIC_END')

    # 初始化 MQTT 客户端
    client = mqtt.Client()
    client.connect(MQTT_BROKER, MQTT_PORT, 60)

    # 启动 MQTT 客户端的网络循环
    client.loop_start()
    client.subscribe(MQTT_TOPIC_END)
    client.on_message = on_message

    try:
        while True:
            time.sleep(1e-10)  # 主线程保持运行

    except KeyboardInterrupt:
        print("Exiting...")
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    start_recive_sensor()















































