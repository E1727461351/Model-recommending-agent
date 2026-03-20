#数据解码和解压缩
import base64
import zlib
import numpy as np
def decode_and_decompress(data,dtype=np.float64,shape=(1,80008,3)):#(data为base64字符串，dtype为数据类型，shape为数据形状)
    try:
        data_compressed = base64.b64decode(data)
        data_bytes = zlib.decompress(data_compressed)
        sensor_data = np.frombuffer(data_bytes, dtype=dtype).reshape(shape)
        return sensor_data
    except Exception as e:
        print(f"Error decoding and decompressing data: {e}")
        return None
















