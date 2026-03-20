


def get_sensor_data(end_num):
    from data_manage_layer.database_operate import DatabaseOperate
    db=DatabaseOperate()
    sensor_table_name='end'+str(end_num)+'_sensor'
    sensor=db.find_latest_complete_group(table_name=sensor_table_name)
    db.close()
    data_str=''
    for s in sensor:
        data_str+=s[-1]
    print("sensor数据获取成功！前100个：",data_str[:100])
    file_path = "C:/Users/Administrator/Desktop/project/code/data.txt"
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(str(data_str))
    return '结果已保存到"C:/Users/Administrator/Desktop/project/code/data.txt"'

def get_device_data(end_num):
    try:
        from data_manage_layer.database_operate import DatabaseOperate
        db=DatabaseOperate()
        mes_table_name='end'+str(end_num)+'_mes'
        scada_table_name='end'+str(end_num)+'_scada'
        mes=db.get_last_record(mes_table_name)
        scada=db.get_last_record(scada_table_name)
        print("mes数据：",mes[3])
        print("scada数据:",scada[3])
        file_path="C:/Users/Administrator/Desktop/project/code/data.txt"
        with open(file_path,"w",encoding='utf-8') as f:
            f.write(str(mes[3]))
            f.write('\n')
            f.write(str(scada[3]))
        return mes[3],scada[3],'结果已保存到"C:/Users/Administrator/Desktop/project/code/data.txt"'
    except Exception as e:
        return f'Error: {str(e)}'






if __name__=='__main__':
    import sys
    #接收输入，分隔符可以是空格或逗号
    if len(sys.argv) == 3:
        end_num = sys.argv[1]
        data_type = sys.argv[2]
        if data_type == 'device':
            res=get_device_data(end_num=end_num)
            print(res)
        if data_type == 'sensor':
            res=get_sensor_data(end_num=end_num)
            print(res)
    else:
        print("非法输入，接收输入必须为：设备编号（如 '1'），数据类型（如'sensor、device'），质量预测应该为sensor，其余应都为device")

        























