def predict(data):
        #质量预测的planning，主要流程：
    #1.从数据库提取指定设备上传的最后一组完整传感器数据
    #2.合并8条数据，做解码得到完整的（80008，3）的原始数据
    #3.做中值滤波模拟特征提取
    #4.使用服务发现机制从模型库寻找合适的计算模型
    #5.计算，获取结果并交给excution处理



    
    try:
        import numpy as np
        model_file='./cnn.h5'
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

#使用CNN预测给定数据集内的所有数据并计算loss
if __name__ == "__main__":
    import numpy as np
    data_path='./data.npy'
    data=np.load(data_path)
    results=[]
    for i in range(data.shape[0]):
        res,conf=predict(data[i:i+1])
        print(f'Sample {i}: {res}{conf}')    #返回结果
        results.append(res)
    #读取csv中存的真实值并计算loss
    true_values_path='./label.csv'
    import pandas as pd
    true_values_df=pd.read_csv(true_values_path)
    true_values=true_values_df['Roughness'].values
    losses=[]
    for i in range(len(results)):
        pred_value=float(results[i].split(': ')[1])
        true_value=true_values[i]
        loss=abs(pred_value - true_value)
        losses.append(loss)
    mean_loss=np.mean(losses)**2
    print(f'Mean Absolute Error over dataset: {mean_loss}')




































