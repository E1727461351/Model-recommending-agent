def predict(data_path):
        #质量预测的planning，主要流程：
    #1.从数据库提取指定设备上传的最后一组完整传感器数据
    #2.合并8条数据，做解码得到完整的（80008，3）的原始数据
    #3.做中值滤波模拟特征提取
    #4.使用服务发现机制从模型库寻找合适的计算模型
    #5.计算，获取结果并交给excution处理

    import json
    import os

    def find_model(model_type, scene, data_type):#服务发现
        try:
            # 获取注册表路径
            from support_layer.get_config import get_config
            config = get_config('./config/config.ini')
            register_table = config.get('register_table', 'path').strip("'\"")
            
            # 验证注册表文件存在
            if not os.path.exists(register_table):
                return "Error: Register table file does not exist"
            
            # 读取注册表
            with open(register_table, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # 查找匹配的模型
            for entry in data:
                if (entry['model_type'] == model_type and 
                    entry['scene'] == scene and 
                    entry['input'] == str(data_type)):
                    return entry['model']
        except Exception as e:
            return f"Error: {str(e)}"



    
    try:
        import numpy as np
        data=np.load(data_path)

        model_file=find_model(model_type='tensorflow',scene='predict_quality',data_type='(1,80008,3)')
        print(model_file)
        #做计算，得到结果
        import tensorflow as tf
        import numpy as np
        from sklearn.preprocessing import StandardScaler
        import os
        os.environ["CUDA_VISIBLE_DEVICES"] = ""  # 禁用 GPU
        os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"
        class RSquare(tf.keras.metrics.Metric):
            """自定义R方（决定系数）指标，用于回归模型评估。
            计算公式为：R² = 1 - (SSE / SST)，其中 SSE 是残差平方和，SST 是总平方和。
            """
            def __init__(self, name='r_square', **kwargs):
                super().__init__(name=name, **kwargs)
                self.sse = self.add_weight(name='sse', initializer='zeros')
                self.sst = self.add_weight(name='sst', initializer='zeros')

            def update_state(self, y_true, y_pred, sample_weight=None):
                y_true = tf.cast(y_true, self.dtype)
                y_pred = tf.cast(y_pred, self.dtype)
                self.sse.assign_add(tf.reduce_sum(tf.square(y_true - y_pred)))
                self.sst.assign_add(tf.reduce_sum(tf.square(y_true - tf.reduce_mean(y_true))))

            def result(self):
                return 1 - (self.sse / (self.sst + tf.keras.backend.epsilon()))

            def reset_states(self):
                self.sse.assign(0.0)
                self.sst.assign(0.0)
        def preprocess_single_sample(data, scaler=None):
            """对单个样本 (1, 80008, 3) 进行标准化"""
            if scaler is None:
                scaler = StandardScaler()
                data_scaled = scaler.fit_transform(data.reshape(-1, data.shape[-1])).reshape(data.shape)
            else:
                data_scaled = scaler.transform(data.reshape(-1, data.shape[-1])).reshape(data.shape)
            return data_scaled
        saved_model = tf.keras.models.load_model(
        model_file,
        custom_objects={'RSquare': RSquare},  # 注意：传递类而非实例
        compile=False)
        scaler = StandardScaler()
        scaler.fit(data[0])
        data_scaled = preprocess_single_sample(data, scaler)
        pred = saved_model.predict(data_scaled, verbose=0)
        #进行结果处理
        res='Roughness: '+str(pred[0][0] if pred.shape == (1, 1) else pred[0])
        conf=1 - 2 * abs(float(pred[0][0]) - 0.5)
        confidence = " Confidence: " + str(conf)
        return res,confidence
    except Exception as e:
        return f'Error: {str(e)}'


def fault_diagnosis(data_path):
    import json
    import statistics
    with open(data_path, 'r', encoding='utf-8') as f:
        data = f.readlines()  # 按行读取
    json_data = [json.loads(line.strip()) for line in data if line.strip()]  # 逐行转为 JSON 对象
    mes_data=json_data[0]
    scada_data=json_data[1]
    try:
        # 验证输入是字符串、列表或字典
        if not isinstance(mes_data, (str, list, dict)):
            return f"Error: mes_data must be string, list, or dict, got {type(mes_data)}"
        if not isinstance(scada_data, (str, list, dict)):
            return f"Error: scada_data must be string, list, or dict, got {type(scada_data)}"

        # 处理 mes_data：字符串按 JSONL 解析，列表/字典统一为列表
        if isinstance(mes_data, str):
            try:
                mes_lines = mes_data.strip().splitlines()
                mes_dicts = [json.loads(line.strip()) for line in mes_lines if line.strip()]
            except json.JSONDecodeError:
                return "Error: Failed to parse mes_data JSON"
        else:
            mes_dicts = [mes_data] if isinstance(mes_data, dict) else mes_data

        # 处理 scada_data：字符串按 JSONL 解析，列表/字典统一为列表
        if isinstance(scada_data, str):
            try:
                scada_lines = scada_data.strip().splitlines()
                scada_dicts = [json.loads(line.strip()) for line in scada_lines if line.strip()]
            except json.JSONDecodeError:
                return "Error: Failed to parse scada_data JSON"
        else:
            scada_dicts = [scada_data] if isinstance(scada_data, dict) else scada_data

        # 提取 mes 数据中的数值
        mes_values = []
        for mes_dict in mes_dicts:
            if not isinstance(mes_dict, dict):
                continue
            quality_data = mes_dict.get("qualityDataFields", [])
            if not isinstance(quality_data, list):
                continue
            for item in quality_data:
                if not isinstance(item, dict):
                    continue
                for key in ["upperSectionSize", "taperSize"]:
                    if key in item:
                        value = item[key]
                        if isinstance(value, (int, float, str)):
                            mes_values.append(float(value))

        # 提取 scada 数据中的数值
        scada_values = []
        for scada_dict in scada_dicts:
            if not isinstance(scada_dict, dict):
                continue
            equipment_data = scada_dict.get("end-node", {}).get("equipmentDataFields", [])
            if not isinstance(equipment_data, list):
                continue
            for item in equipment_data:
                if not isinstance(item, dict):
                    continue
                for key in ["rapidTraverse", "roughRetractAmount"]:
                    if key in item:
                        value = item[key]
                        if isinstance(value, (int, float, str)):
                            scada_values.append(float(value))

        # 合并所有数值
        all_values = mes_values + scada_values

        # 检查是否有有效数据
        if not all_values:
            return "Error: No valid numerical data found"

        # 计算平均值、方差和最大值
        average = sum(all_values) / len(all_values)
        variance = statistics.variance(all_values) if len(all_values) > 1 else 0  # 样本方差，需 >1 个数据
        max_value = max(all_values)
        return average,variance,max_value

    except Exception as e:
        return f"Error: {str(e)}"


def query_status(data_path):
    with open(data_path,'r',encoding='utf-8') as f:
        data=f.read()
    return data,"成功获取设备数据"

def preprocess_data(data_shape,data_path):
    with open(data_path,'r',encoding='utf-8') as f:
        data=f.read()
    from support_layer.data_decryption import decode_and_decompress
    try:
        decode_data=decode_and_decompress(data=data)
        file_path = "C:/Users/Administrator/Desktop/project/code/pre_data.npy"  
        import numpy as np
        np.save(file_path,decode_data)
        return "结果已保存到:C:/Users/Administrator/Desktop/project/code/pre_data.npy"

    except Exception as e:
        return f'Error: {str(e)}'
        

def extract_features(data_shape,data_path):
    import numpy as np
    data=np.load(data_path)
    from scipy.signal import medfilt
    denoised_data = medfilt(data, kernel_size=( 1,3,1))  # 对每个通道进行中值滤波模拟特征提取
    file_path = "C:/Users/Administrator/Desktop/project/code/feature.npy"  
    import numpy as np
    np.save(file_path,denoised_data)
    return "结果已保存到:C:/Users/Administrator/Desktop/project/code/feature.npy"



#修改prompt,json的内容
def reverse_prompt(operation,label,text):
    import json
    import os
    file_path = r'C:\Users\Administrator\Desktop\project\code\prompt.json'
    # 确保文件存在
    if not os.path.exists(file_path):
        return f"文件 {file_path} 不存在。"
    # 读取JSON文件
    if operation == "change":
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            # 检查是否包含指定的label
            if label in data:
                data[label] = text
            else:
                return f"标签 {label} 不存在于文件 {file_path} 中。"
            # 将修改后的数据写回文件
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            return f"成功修改文件  中的标签 {label}的内容。"
        except json.JSONDecodeError:
            return f"文件 {file_path} 不是有效的JSON格式。"
    if operation == "add":
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f) 
            # 添加新的标签和内容
            data[label] += text
            # 将修改后的数据写回文件
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            return f"成功添加标签 {label} 和内容到文件 {file_path} 中。"
        except json.JSONDecodeError:
            return f"文件 {file_path} 不是有效的JSON格式。"


if __name__=='__main__':
    import sys
    #接收输入，分隔符可以是空格或逗号
    if len(sys.argv) == 4:
        scene = sys.argv[1]
        data_shape = sys.argv[2]
        data_path = sys.argv[3].strip("'\"")
        if scene == '传感器数据预处理':
            res=preprocess_data(data_path=data_path,data_shape=data_shape)
            print(res)
        elif scene =='传感器数据特征提取':
            res=extract_features(data_path=data_path,data_shape=data_shape)
            print(res)
        elif scene == '粗糙度预测':
            res=predict(data_path=data_path)
            print(res)
        elif scene == '设备数据特征提取':
            res=fault_diagnosis(data_path=data_path)
            print("均值：",res[0],"方差：",res[1],"最大值：",res[2])
    elif len(sys.argv) == 3:
        scene = sys.argv[1]
        data_path = sys.argv[2].strip("'\"")
        if scene == '设备状态查询':
            res=query_status(data_path=data_path)
            print(res)
    else:
        print("非法输入，接收输入必须为：计算场景（如 '粗糙度预测'），数据格式（如'1,80008,3'），数据文件路径")















