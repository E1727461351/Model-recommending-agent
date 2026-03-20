#从config文件中获取配置
import configparser
import os

def get_config(file):#(file为配置文件路径)
    if not os.path.exists(file):
        print(f"Config file {file} does not exist.")
        return None
    # 读取配置文件
    try:
        config = configparser.ConfigParser()
        config.read(file)
        
        return config
    except Exception as e:
        print(f"Error reading config file: {e}")
        return None






