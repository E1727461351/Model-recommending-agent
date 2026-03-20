#数据加密
import numpy as np
import base64
import zlib

def encode_and_compress(data,dtype='utf-8'):#(data应为numpy数组，dtype为编码格式，默认utf-8)
    try:
        data_bytes = data.tobytes()
        data_compressed = zlib.compress(data_bytes)
        data_base64 = base64.b64encode(data_compressed).decode(dtype)
        return data_base64
    except Exception as e:
        print(f"Error encoding and compressing data: {e}")
        return None