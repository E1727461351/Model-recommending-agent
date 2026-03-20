#创建新线程运行所有子程序
import threading
from get_data import *
from get_mac import *
from update_state import *
from data_form_transition import *
from get_sensor import *

def main():
    t1=threading.Thread(target=start_mac_monitor)
    t1.start()
    
    t2=threading.Thread(target=start_get_api_data)
    t2.start()

    t3=threading.Thread(target=start_data_form_transition)
    t3.start()

    t4=threading.Thread(target=start_recive_sensor)
    t4.start()

#主程序入口
if __name__ == '__main__':
    main()