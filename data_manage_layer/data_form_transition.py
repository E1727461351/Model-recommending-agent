#此代码用于将接收到的节点数据转换为图形所需的格式，仍是因为当前拓扑图组件的限制
#包括两部分内容，第一部分是将节点数据构建为树形结构，第二部分是构建每个节点的详细信息
#最终输出的json文件包括两个主要部分：common_attrs_array 和 unique_node_data_array
# common_attrs_array 描述了节点的层级关系（云节点、边缘节点、设备节点）
# unique_node_data_array 提供了每个节点的详细信息，包括其类型和相关
# 后续应该按照对齐表的设计要求进行调整

import json
import time

#修改为graph需要的格式
def transform_data(input_data):
    # Step 1: Build common_attrs_array (tree structure)
    common_attrs_array = []
    edge_nodes = []
    device_nodes = []

    # Classify nodes into Cloud, edge, and device
    for node in input_data:
        common_attrs = node["common-attrs"]
        node_type = common_attrs["nodeType"].lower() if common_attrs["nodeType"] == "Cloud" else "edge" if "edge" not in common_attrs else "device"
        
        simplified_node = {
            "nodeName": common_attrs["nodeName"],
            "type": node_type,
            "status": common_attrs["nodeStatus"],
            "mac_address": common_attrs["mac_address"],
        }

        if node_type == "device":
            simplified_node["order"] = int(common_attrs["preNode"]) + 1 if "preNode" in common_attrs else 0
            simplified_node["edge"] = common_attrs["edge"]
            device_nodes.append(simplified_node)
        elif node_type == "edge":
            simplified_node["children"] = []
            edge_nodes.append(simplified_node)
        elif node_type == "cloud":
            simplified_node["children"] = []
            common_attrs_array.append(simplified_node)

    # Build the tree: Cloud -> edge -> device
    cloud_node = common_attrs_array[0]
    for edge in edge_nodes:
        edge_children = [device for device in device_nodes if device["edge"] == edge["nodeName"]]
        edge["children"] = edge_children
        cloud_node["children"].append(edge)

    # Step 2: Build unique_node_data_array
    unique_node_data_array = []
    for node in input_data:
        common_attrs = node["common-attrs"]
        node_type = "cloud" if common_attrs["nodeType"] == "Cloud" else "edge" if "edge" not in common_attrs else "device"
        
        node_data = {
            "nodeName": common_attrs["nodeName"],
            "type": node_type,
        }

        # Add serviceComponents (Cloud)
        if "dcloud-node" in node:
            node_data["serviceComponents"] = node["dcloud-node"]["serviceComponents"]
            node_data["Overall Equipment Effectiveness"] = 88  # Example value
            node_data["Capacity Utilization"] = 85  # Example value

        # Add equipmentDataFields and qualityDataFields (edge/device)
        if "edge-node" in node:
            equipment_fields = node["edge-node"]["equipmentDataFields"]
            quality_fields = node["edge-node"]["qualityDataFields"]
            node_data["equipmentDataFields"] = [{"fieldName": k, "fieldType": v} for field in equipment_fields for k, v in field.items()]
            node_data["qualityDataFields"] = [{"fieldName": k, "fieldType": v} for field in quality_fields for k, v in field.items()]
        elif "end-node" in node:
            equipment_fields = node["end-node"]["equipmentDataFields"]
            quality_fields = node["end-node"]["qualityDataFields"]
            node_data["equipmentDataFields"] = [{"fieldName": k, "fieldType": v} for field in equipment_fields for k, v in field.items()]
            node_data["qualityDataFields"] = [{"fieldName": k, "fieldType": v} for field in quality_fields for k, v in field.items()]

        unique_node_data_array.append(node_data)

    return {
        "common_attrs_array": common_attrs_array,
        "unique_node_data_array": unique_node_data_array
    }

def start_data_form_transition():
    while True:
        #读取json文件，将存活节点标记为alive
        with open('./jsons/recive_data.json', 'r') as f:
            data = json.load(f)
        with open('./jsons/mac_addresses.json', 'r') as f:
            mac_addresses = json.load(f)

        for node in data:
            node['common-attrs']['nodeStatus'] = 'dead'
            if node.get('common-attrs', {}).get('mac_address') in mac_addresses:
                node['common-attrs']['nodeStatus'] = 'alive'
            

        #将文件格式修改为graph需要的格式

        # Transform data
        output_data = transform_data(data)

        # Save output JSON
        with open("./jsons/graph.json", "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)

        print("数据格式转换完成！结果已保存到 graph.json")
        time.sleep(5) 