import os
import numpy as np
from sklearn.preprocessing import StandardScaler
import warnings
import tensorflow as tf
import random,sys
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # 只显示error
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings("ignore")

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

#用cpu
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'  # 禁用GPU
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'


def check_gpu():
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        print(f"检测到 {len(gpus)} 个GPU，使用GPU进行计算。")
    else:
        print("未检测到GPU，将使用CPU运行。")

def preprocess_single_sample(data, scaler=None):
    """对单个样本 (1, 80008, 3) 进行标准化"""
    if scaler is None:
        scaler = StandardScaler()
        data_scaled = scaler.fit_transform(data.reshape(-1, data.shape[-1])).reshape(data.shape)
    else:
        data_scaled = scaler.transform(data.reshape(-1, data.shape[-1])).reshape(data.shape)
    return data_scaled


def big_model_main(data):
    """data: np.ndarray, shape (1, 80008, 3)，返回该样本的预测值"""
    saved_model = tf.keras.models.load_model(
    './cnn.h5',
    custom_objects={'RSquare': RSquare},  # 注意：传递类而非实例
    compile=False)
    train_data = np.load('./test_data.npy')
    scaler = StandardScaler()
    scaler.fit(train_data.reshape(-1, train_data.shape[-1]))
    data_scaled = preprocess_single_sample(data, scaler)
    pred = saved_model.predict(data_scaled, verbose=0)
    pre_res=pred[0][0] if pred.shape == (1, 1) else pred[0]
    res="success,result="+str(pre_res)
    return res


if __name__ == '__main__':
    raw_data=np.load('./test_data.npy')
    from scipy.signal import medfilt
    raw_data=medfilt(raw_data, kernel_size=(1, 3, 1))
     # 获取命令行参数
    if len(sys.argv) > 1:
        # 取所有参数，并按逗号或空格分割为整数列表
        Input = list(map(int, sys.argv[1:]))
        for rand in Input:
            proc_data =raw_data[rand:rand+1]  # 获取原始数据
            res=big_model_main(proc_data)
            print(f"{rand} 号设备当前产品的粗糙度预测结果为：{res}")
    else:
        print("请在命令行传入设备编号参数，例如：python predict_quality.py 1")
    
    


