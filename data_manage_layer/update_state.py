import json
import random

def update_state_json(file_path):
    """
    随机更改 JSON 文件中所有节点的 Overall Equipment Effectiveness 和 Capacity Utilization 的数值，
    并替换 当前节点的值为指定的新值。

    :param file_path: JSON 文件路径
    :param new_node_name: 替换 当前节点 的新值
    """
    try:
        # 读取 JSON 文件
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        # 遍历所有节点
        for node in data:

            # 随机更新 Overall Equipment Effectiveness 和 Capacity Utilization 的值
            if "statedata" in node:
                for item in node["statedata"]:
                    if "Overall Equipment Effectiveness" in item:
                        item["Overall Equipment Effectiveness"] = random.randint(80, 100)
                    if "Capacity Utilization" in item:
                        item["Capacity Utilization"] = random.randint(80, 100)

        # 将更新后的数据写回 JSON 文件
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print(f"JSON 文件已更新")

    except FileNotFoundError:
        print(f"文件 {file_path} 未找到！")
    except json.JSONDecodeError:
        print(f"文件 {file_path} 不是有效的 JSON 格式！")
    except Exception as e:
        print(f"更新 JSON 文件时发生错误：{e}")

# 示例调用
update_state_json('./jsons/state.json')