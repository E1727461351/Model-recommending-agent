'''
从MQTT中实时获取当前存活的节点对应的MAC地址
'''
import paho.mqtt.client as mqtt
import configparser
import json
import uuid
import time
from multiprocessing import Manager
import  os

# 保存 MAC 地址到文件

def save_mac_addresses_to_file(mac_addresses, mac_file):
    # 将当前 MAC 地址列表转换为 JSON 格式
    new_content = json.dumps(list(mac_addresses.keys()))
    
    # 如果文件不存在或内容发生变化，才更新文件
    if not os.path.exists(mac_file) or open(mac_file, 'r').read() != new_content:
        with open(mac_file, 'w') as file:
            file.write(new_content)

# 打印当前的 MAC 地址列表
def display_mac_addresses(mac_addresses):
    print(f"Current MAC addresses: {list(mac_addresses.keys())}")

# MQTT 客户端的回调函数
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected successfully")
        client.subscribe(userdata["MQTT_TOPIC_MAC"])
    else:
        print(f"Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    message = msg.payload.decode()
    shared_mac_addresses = userdata["shared_mac_addresses"]
    mac_timeout = userdata["MAC_TIMEOUT"]
    mac_file = userdata["MAC_FILE"]

    shared_mac_addresses[message] = time.time() + mac_timeout
    # display_mac_addresses(shared_mac_addresses)
    if not os.path.exists(mac_file) or open(mac_file, 'r').read() != shared_mac_addresses:
        save_mac_addresses_to_file(shared_mac_addresses, mac_file)

# 定期发送本地 MAC 地址
def send_mac(client, mac_address, topic):
    client.publish(topic, mac_address)
    print(f"Sent MAC address: {mac_address}")

# 检查超时的 MAC 地址
def check_timeouts(shared_mac_addresses, mac_timeout, mac_file):
    current_time = time.time()
    expired_macs = [mac for mac, expiry in shared_mac_addresses.items() if expiry < current_time]
    if expired_macs:  # 只有当有超时的 MAC 地址时才更新文件
        for mac in expired_macs:
            del shared_mac_addresses[mac]
        save_mac_addresses_to_file(shared_mac_addresses, mac_file)

# 主程序逻辑封装为函数
def start_mac_monitor(config_file='config/config.ini'):
    # 读取配置文件
    config = configparser.ConfigParser()
    config.read(config_file)

    MQTT_BROKER = config.get('MQTT', 'BROKER')
    MQTT_PORT = config.getint('MQTT', 'PORT')
    MQTT_TOPIC_MAC = config.get('MQTT', 'TOPIC_MAC')
    MAC_FILE = "./jsons/mac_addresses.json"  # 存储 MAC 地址的文件
    CHECK_INTERVAL = 5  # 检查和发送间隔时间
    MAC_TIMEOUT = 5  # MAC 地址超时时间（秒）

    # 获取本地设备的 MAC 地址
    mac_address = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff)
                            for elements in range(0, 2*6, 8)][::-1])

    # 使用共享字典存储 MAC 地址
    manager = Manager()
    shared_mac_addresses = manager.dict()
    shared_mac_addresses[mac_address] = time.time() + MAC_TIMEOUT  # 初始化时保存自己的 MAC 地址

    # 初始化 MQTT 客户端
    client = mqtt.Client(userdata={
        "shared_mac_addresses": shared_mac_addresses,
        "MAC_TIMEOUT": MAC_TIMEOUT,
        "MAC_FILE": MAC_FILE,
        "MQTT_TOPIC_MAC": MQTT_TOPIC_MAC
    })
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(MQTT_BROKER, MQTT_PORT, 60)

    # 启动 MQTT 客户端的网络循环
    client.loop_start()

    try:
        while True:
            send_mac(client, mac_address, MQTT_TOPIC_MAC)
            shared_mac_addresses[mac_address] = time.time() + MAC_TIMEOUT  # 更新自己的 MAC 地址超时时间
            time.sleep(1)
            check_timeouts(shared_mac_addresses, MAC_TIMEOUT, MAC_FILE)
            print(f"Suceessfully saved MAC addresses!")
            display_mac_addresses(shared_mac_addresses)
            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        print("Exiting...")
        client.loop_stop()
        client.disconnect()

# 如果作为主程序运行
if __name__ == '__main__':
    start_mac_monitor()