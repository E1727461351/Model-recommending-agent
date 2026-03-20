import logging
# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s -- %(levelname)s -- %(message)s',
    handlers=[
        logging.FileHandler('./log/imos.log', mode='a'),  # 追加模式保存到 imos.log
        logging.StreamHandler()  # 同时输出到控制台
    ]
)
logger = logging.getLogger(__name__)

# logger.info(f"这是一条测试 {str(float(0.001))}")
