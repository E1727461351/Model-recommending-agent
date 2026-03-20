#节点拓扑序列管理,用于存储和管理节点的拓扑结构,单节点包含了节点的基本信息和连接关系，分别有lnode,rnode,type,status,num,mes_data,scada_data,sensor_data等属性
#规则限制：
#1.只能有一个cloud节点
#2.节点编号唯一且由用户定义,默认0为cloud节点，其余节点编号必须由用户指定且不能重复
#3.节点类型只能为cloud或edge
#4.节点状态只能为alive或dead
#5.增加节点时，必须指定节点类型，编号和状态,不可以重复添加节点
#6.删除节点时，必须指定节点编号，且删除只是代表节点暂时下线，节点数据仍然保留，拓扑结构不变
#7.查找节点时，必须指定节点编号，返回节点的所有属性
#8.更新节点数据时，必须指定节点编号和要更新的数据，其他属性不变
#
class Node:
    def __init__(self, lnode=None, rnode=None, node_type=None, status=None,num=None, mes_data=None, scada_data=None, sensor_data=None):
        self.lnode = lnode  # 左节点
        self.rnode = rnode  # 右节点
        self.type = node_type  # 节点类型
        self.status = status  # 节点状态
        self.num = num  # 节点编号
        self.mes_data = mes_data  # MES数据
        self.scada_data = scada_data  # SCADA数据
        self.sensor_data = sensor_data  # 传感器数据


# 节点拓扑序列管理类,主要功能有添加节点、删除节点、查找节点、更新节点数据，保存整个拓扑结构等
class NodeTopology:

    def __init__(self):
        self.nodes = {}  # 用字典存储节点，键为节点编号，值为Node对象
        self.node_num = 0  # 当前节点数量
        self.topploy_file = './topology.txt'  # 拓扑文件路径
        self.load_topology(self.topploy_file)  # 初始化时加载拓扑文件

    def add_node(self, lnode=None, rnode=None, node_type=None, status='dead', num=None,mes_data=None, scada_data=None, sensor_data=None):#(lnode为左节点,rnode为右节点,node_type为节点类型,status为节点状态,mes_data为MES数据,scada_data为SCADA数据,sensor_data为传感器数据)
        #当编号为num的节点已存在时，拒绝添加
        if num in self.nodes:
            print(f"Node {num} already exists.")
            return None
        if node_type == 'cloud' and any(n.type == 'cloud' for n in self.nodes.values()):
            print("Only one cloud node is allowed.")
            return None
        elif node_type not in ['cloud', 'end']:
            print("Node type must be 'cloud' or 'end'.")
            return None
        elif status not in ['alive', 'dead']:
            print("Node status must be 'alive' or 'dead'.")
            return None
        elif lnode is not None and lnode not in self.nodes:
            print(f"Left node {lnode} does not exist.")
            return None
        else:
            node=Node(lnode, rnode, node_type, status, num,mes_data, scada_data, sensor_data)
            self.nodes[self.node_num] = node
            if node_type == 'end' :
                #将左节点的右节点设置为当前节点
                if lnode is not None:
                    if self.nodes[lnode].type != 'cloud':
                        self.nodes[lnode].rnode = num
                    #如果左节点是cloud节点，则将当前节点添加到左节点的右节点列表中
                    else:
                        self.nodes[lnode].rnode.append(num)
            if node_type == 'cloud':
                node.num = 0
                node.rnode = []
            if num<= self.node_num:
                self.node_num += 1
            self.save_topology(self.topploy_file)#保存拓扑文件
            self.update_node_data(num, mes_data, scada_data, sensor_data)#更新节点数据
            return self.node_num

    def remove_node(self, num):#(num为节点编号)
        if num in self.nodes:
            self.nodes[num].status = 'dead'
            self.save_topology(self.topploy_file)
            print(f"Node {num} marked as dead.")
        else:
            print(f"Node {num} does not exist.")

    def find_node(self, num):#(num为节点编号)
        return self.nodes.get(num, None)

    def update_node_data(self, num, mes_data=None, scada_data=None, sensor_data=None):#(num为节点编号,mes_data为MES数据,scada_data为SCADA数据,sensor_data为传感器数据)
        node = self.find_node(num)
        if node:
            if mes_data is not None:
                node.mes_data = mes_data
            if scada_data is not None:
                node.scada_data = scada_data
            if sensor_data is not None:
                node.sensor_data = sensor_data
        else:
            print(f"Node {num} does not exist.")

    def save_topology(self, file_path):#(file_path为保存文件路径),保存拓扑结构,每行一个节点，格式为num,lnode,rnode,type,status,mes_data,scada_data,sensor_data,最后两行保存节点数量和最大节点编号
        try:
            with open(file_path, 'w') as f:
                for num, node in self.nodes.items():
                   f.write(f"{num},{node.lnode},{node.rnode},{node.type},{node.status},{node.mes_data},{node.scada_data},{node.sensor_data}\n")
                f.write(f"Total nodes: {len(self.nodes)}\n")
            print(f"Topology saved to {file_path}.")
        except Exception as e:
            print(f"Error saving topology: {e}")

    def load_topology(self, file_path):#(file_path为加载文件路径)
        try:
            with open(file_path, 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) == 8:
                        num = int(parts[0])
                        lnode = int(parts[1]) if parts[1] != 'None' else None
                        rnode = []
                        if parts[2] != 'None' and parts[2] != '[]':
                            rnode = int(parts[2])
                        elif parts[2] == '[]':
                            rnode = []
                        else:
                            rnode = None
                        node_type = parts[3] if parts[3] != 'None' else None
                        status = parts[4] if parts[4] != 'None' else None
                        mes_data = parts[5] if parts[5] != 'None' else None
                        scada_data = parts[6] if parts[6] != 'None' else None
                        sensor_data = parts[7] if parts[7] != 'None' else None
                        node = Node(lnode, rnode, node_type, status, mes_data, scada_data, sensor_data)
                        self.nodes[num] = node
                        self.node_num = max(self.node_num, num)
                    elif line.startswith("Total nodes:"):
                        self.total_node_num = int(line.split(':')[1].strip())
                        continue

            print(f"Topology loaded from {file_path}.")
        except FileNotFoundError:
            print(f"Topology file {file_path} not found. Starting with an empty topology.")
        except Exception as e:
            print(f"Error loading topology: {e}")

    def get_topology_graph(self):#获取拓扑结构的图形表示，返回一个字典，键为节点编号，值为该节点连接的节点列表
        graph = {}
        for num, node in self.nodes.items():
            if node.type == 'cloud':
                graph[num] = node.rnode  # cloud节点的rnode是一个列表
            else:
                graph[num] = []
                if node.lnode is not None:
                    graph[num].append(node.lnode)
                if node.rnode is not None:
                    graph[num].append(node.rnode)
        return graph

    def clean_topology(self):#清空拓扑结构
        self.nodes = {}
        self.node_num = 0
        self.save_topology(self.topploy_file)

if __name__ == "__main__":
    topology = NodeTopology()
    if len(topology.nodes) == 0:
        topology.add_node(node_type='cloud', num=0,status='dead')
        topology.add_node(lnode=0,num=1, node_type='end', status='dead')
        topology.add_node(lnode=1,num=2, node_type='end', status='dead')
        topology.add_node(lnode=2,num=3, node_type='end', status='dead')
        topology.add_node(lnode=0,num=4, node_type='end', status='dead')
        topology.add_node(lnode=4,num=5, node_type='end', status='dead')
        topology.add_node(lnode=5,num=6, node_type='end', status='dead')
        topology.add_node(lnode=0,num=7, node_type='end', status='dead')
        topology.add_node(lnode=7,num=8, node_type='end', status='dead')
        topology.add_node(lnode=8,num=9, node_type='end', status='dead')
        print(topology.get_topology_graph())
        # topology.clean_topology()












