'''
从mes和scada中实时获取当前存在节点的数据，存两份，一份为json文件，用于现阶段的拓扑图展示，一份存入数据库，用于后续的数据分析，后续应该只保留数据库存储
同时要考虑定期清理数据，防止数据量过大
'''
import requests
import json
import configparser
import time
from support_layer.get_device_mac import read_mac_address
from database_operate import DatabaseOperate
from update_state import update_state_json

# 定义函数根据 MAC 地址判断节点类型，并获取节点名称
def get_node_type_and_name(node_data, mac_address):
    import configparser
    # 加载配置文件
    config = configparser.ConfigParser()
    config.read('config/config.ini')
    mac_dict=config['mac_dict']['dict']
    mac_dict=eval(mac_dict)  #将字符串转换为字典
    #在mac_dict中查找对应的节点类型和名称
    if mac_address in mac_dict:
        if mac_dict[mac_address] == 0:
            return 'cloud', mac_address  # 云端节点
        else:
            return 'end', mac_address  # 边缘节点或终端节点
    return None, None  # 如果没有匹配的节点，返回 None

#定义接口函数供其他程序调用
def start_get_api_data():
    while True:
        # 加载配置文件
        config = configparser.ConfigParser()
        config.read('config/config.ini')

        # 从配置文件中获取 API 地址
        scada_url = config["api_urls"]["scada"]
        mes_url = config["api_urls"]["mes"]
        woqu_host='111.0.75.198'
        woqu_port='48132'
        woqu_user='znzz'
        woqu_pwd='Password123!'
        woqu_db='znzz'

        # 数据库连接配置
        db = DatabaseOperate(host='localhost', user='root', password='password', database='znzz')
        db_woqu = DatabaseOperate(host=woqu_host, port=woqu_port,user=woqu_user, password=woqu_pwd, database=woqu_db)

        # 尝试从 API 获取数据
        try:
            response_scada = requests.get(scada_url, timeout=10)

            # 检查请求是否成功
            if response_scada.status_code == 200:
                scada_data = response_scada.json()

                # 获取自身 MAC 地址并判断节点类型和名称
                mac_address = read_mac_address()
                own_node_type, own_node_name = get_node_type_and_name(scada_data, mac_address)
                

                # 将节点类型和名称保存到 type.json 文件
                with open('./jsons/type.json', 'w', encoding='utf-8') as f:
                    json.dump({'node_type': own_node_type, 'node_name': own_node_name}, f, ensure_ascii=False, indent=4)

                # 根据节点类型决定后续操作
                if own_node_type == "cloud":
                    print(f"节点类型为 cloud，节点名称为 {own_node_name}，继续接收 mes 数据。")
                    #更新status
                    state_data_file = './jsons/state.json'
                    update_state_json(state_data_file)

                    # 尝试获取 mes 数据
                    response_mes = requests.get(mes_url, timeout=10)
                    if response_mes.status_code == 200:
                        mes_data = response_mes.json()

                        # 创建一个字典来存储合并的数据
                        merged_data = {}

                        # 先处理 scada.json 数据以保持结构
                        for node in scada_data:
                            # 提取节点名称
                            common_attrs = node.get('common-attrs', {})
                            node_name = common_attrs.get('nodeName')
                            if node_name:
                                merged_data[node_name] = node  # 以 scada 数据初始化
                            #将scada数据插入数据库，同时将对应mac的mes数据插入数据库
                            if node_name != 'Cloud':
                                mac = node.get('common-attrs', {}).get('mac_address', '')
                                config = configparser.ConfigParser()
                                config.read('config/config.ini')
                                mac_dict=config['mac_dict']['dict']
                                mac_dict=eval(mac_dict)  #将字符串转换为字典

                                db.insert_scada_data('end'+str(mac_dict.get(mac, 'unknown'))+'_scada', mac, json.dumps(node, ensure_ascii=False))
                                db_woqu.insert_scada_data('end'+str(mac_dict.get(mac, 'unknown'))+'_scada', mac, json.dumps(node, ensure_ascii=False))


                        # 处理 mes.json 数据并合并到相应的节点中
                        for node in mes_data:
                            node_name = node.get('nodeName')
                            if node_name != 'Cloud':
                                device_num=node_name[-1]  #假设节点名称格式为 endX
                                config = configparser.ConfigParser()
                                config.read('config/config.ini')
                                mac_dict=config['mac_dict']['dict']
                                mac_dict=eval(mac_dict)  #将字符串转换为字典
                                #将字典中值对应的键作为mac地址
                                mac = list(mac_dict.keys())[list(mac_dict.values()).index(int(device_num))] if int(device_num) in mac_dict.values() else 'unknown'

                                db.insert_mes_data('end'+str(mac_dict.get(mac, 'unknown'))+'_mes', mac, json.dumps(node, ensure_ascii=False))
                                db_woqu.insert_mes_data('end'+str(mac_dict.get(mac, 'unknown'))+'_mes', mac, json.dumps(node, ensure_ascii=False))
                            if node_name:
                                
                                if node_name in merged_data:
                                    # 确定节点类型键
                                    merged_node = merged_data[node_name]
                                    node_type_key = None
                                    for key in ['edge-node', 'end-node', 'dcloud-node']:
                                        if key in merged_node:
                                            node_type_key = key
                                            break

                                    # 将 qualityDataFields 合并到节点类型部分
                                    if node_type_key:
                                        # 初始化 qualityDataFields 列表
                                        if 'qualityDataFields' not in merged_node[node_type_key]:
                                            merged_node[node_type_key]['qualityDataFields'] = []
                                        # 合并 qualityDataFields
                                        merged_node[node_type_key]['qualityDataFields'].extend(node.get('qualityDataFields', []))
                                    else:
                                        # 如果未找到节点类型键，创建它
                                        merged_node['qualityDataFields'] = node.get('qualityDataFields', [])
                                else:
                                    # mes.json 中的节点不在 scada.json 中，创建新条目
                                    merged_data[node_name] = {
                                        'common-attrs': {
                                            'nodeName': node_name
                                        },
                                        'qualityDataFields': node.get('qualityDataFields', [])
                                    }

                        # 将合并的数据字典转换为列表
                        final_data = list(merged_data.values())

                        # 将合并的数据写入 JSON 文件
                        with open('./jsons/recive_data.json', 'w', encoding='utf-8') as f:
                            json.dump(final_data, f, ensure_ascii=False, indent=4)
                        print("合并的数据已写入 'recive_data.json'。")
                    else:
                        raise ValueError("无法从 mes API 获取数据。")
                else:
                    print(f"节点类型为非 cloud（{own_node_type}），节点名称为 {own_node_name}，清空 'recive_data.json' 文件，程序结束。")
                    # 清空 recive_data.json 文件
                    with open('./jsons/recive_data.json', 'w', encoding='utf-8') as f:
                        f.write('')  # 清空文件内容
                    break  # 结束程序
            else:
                raise ValueError("无法从 scada API 获取数据。")
        except (requests.RequestException, ValueError) as e:
            # 如果无法连接到 API 或请求失败，清空 recive.json 文件
            with open('./jsons/recive_data.json', 'w', encoding='utf-8') as f:
                f.write('')  # 清空文件内容
            print(f"发生错误: {e}，'recive_data.json' 文件已清空。")
        
        # 每次执行完等待 5 秒
        time.sleep(5)

if __name__=='__main__':
    start_get_api_data()

