import json

def process_data(nodename):
    file_name=r"C:\Users\Administrator\Desktop\project\code\machine_status.json"
    with open(file_name, 'r', encoding='utf-8') as f:
        data = json.load(f)
    #无论nodename是end1还是1，都应视为'end1'
    if nodename.startswith("end"):
        nodename = nodename.lower()
    else:
        nodename = f"end{nodename}"
    for node in data:
        common = node.get("common-attrs", {})
        if common.get("nodeName") == nodename:
            # 兼容 edge-node 和 end-node
            node_data = node.get("edge-node") or node.get("end-node")
            if not node_data:
                return f"{nodename} 未找到设备数据"
            # 设备数据
            eq_fields = node_data.get("equipmentDataFields", [])
            ql_fields = node_data.get("qualityDataFields", [])
            # 提取四个指标
            rapidTraverse = next((v["rapidTraverse"] for v in eq_fields if "rapidTraverse" in v), None)
            roughRetractAmount = next((v["roughRetractAmount"] for v in eq_fields if "roughRetractAmount" in v), None)
            upperSectionSize = next((v["upperSectionSize"] for v in ql_fields if "upperSectionSize" in v), None)
            taperSize = next((v["taperSize"] for v in ql_fields if "taperSize" in v), None)
            values = [rapidTraverse, roughRetractAmount, upperSectionSize, taperSize]
            if None in values:
                return f"{nodename} 数据不完整: {values}"
            #结果保存到data.json文件中
            with open(r"C:\Users\Administrator\Desktop\project\code\data.json", 'w', encoding='utf-8') as f:
                json.dump({
                    "nodename": nodename,
                    "rapidTraverse": rapidTraverse,
                    "roughRetractAmount": roughRetractAmount,
                    "upperSectionSize": upperSectionSize,
                    "taperSize": taperSize
                }, f, ensure_ascii=False, indent=4)
            return {
                "nodename": nodename,
                "rapidTraverse": rapidTraverse,
                "roughRetractAmount": roughRetractAmount,
                "upperSectionSize": upperSectionSize,
                "taperSize": taperSize
            }
    return f"未找到节点 {nodename}"

# 示例用法
if __name__ == "__main__":
    #从命令行获取节点名称
    import sys
    if len(sys.argv) < 2:
        print("请提供节点名称，例如：python process_data.py end1")
        sys.exit(1)
    nodename = sys.argv[1]
    result = process_data(nodename)
    print(result)