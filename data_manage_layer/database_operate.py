#数据库管理操作，主要提供设备数据的增加、查找功能，删除暂不考虑，但并保留接口
#查找功能只提供查找最后一条数据
#支持多设备数据存储，设备数据表可动态创建，删除
#数据库名称为znzz
#表头为endX_mes, endX_scada, endX_sensor,endX_features,X为节点编号，除cloud节点外其他节点均可创建表，每个节点在生成时创建对应的4张表，掉线后不删除表
#表结构：id（自增主键），timestamp（时间戳），node_mac（节点mac地址），value（节点值，文本格式）

import mysql.connector

class DatabaseOperate:
    def __init__(self, host='localhost', user='root',port='3306', password='password', database='znzz'):
        self.connection = mysql.connector.connect(
            host=host,
            user=user,
            port=port,
            password=password,
            database=database
        )
        self.cursor = self.connection.cursor()

    def create_database(self, database_name):#创建数据库
        try:
            self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
            self.connection.commit()
        except Exception as e:
            print(f"Error creating database: {e}")

    def create_table(self, table_name):#创建表
        sql = '''
    CREATE TABLE IF NOT EXISTS {} (
        id INT AUTO_INCREMENT PRIMARY KEY,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        node_mac VARCHAR(255),
        value MEDIUMTEXT
    )'''.format(table_name)
        try:
            self.cursor.execute(sql)
            self.connection.commit()
        except Exception as e:
            print(f"Error creating table: {e}")

    def delete_table(self, table_name):#删除表
        sql = f"DROP TABLE IF EXISTS {table_name}"
        try:
            self.cursor.execute(sql)
            self.connection.commit()
        except Exception as e:
            print(f"Error deleting table: {e}")

    def insert_mes_data(self, table_name, mac, data):#插入mse数据
        sql = "INSERT INTO {} (node_mac, value) VALUES (%s, %s)".format(table_name)
        try:
            self.cursor.execute(sql, (mac, data))
            self.connection.commit()
        except Exception as e:
            print(f"Error inserting data: {e}")

    def insert_scada_data(self, table_name, mac, data):#插入scada数据
        sql = "INSERT INTO {} (node_mac, value) VALUES (%s, %s)".format(table_name)
        try:
            self.cursor.execute(sql, (mac, data))
            self.connection.commit()
        except Exception as e:
            print(f"Error inserting data: {e}")

    def insert_features_data(self, table_name, mac, data):#插入features数据
        sql = "INSERT INTO {} (node_mac, value) VALUES (%s, %s)".format(table_name)
        try:
            self.cursor.execute(sql, (mac, data))
            self.connection.commit()
        except Exception as e:
            print(f"Error inserting data: {e}")

    def insert_sensor_data(self, table_name, mac, label,section,data):#插入sensor数据
        sql = "INSERT INTO {} (node_mac, label, section,value) VALUES (%s, %s, %s, %s)".format(table_name)
        try:
            self.cursor.execute(sql, (mac, label,section,data))
            self.connection.commit()
        except Exception as e:
            print(f"Error inserting data: {e}")

    def get_last_record(self,table_name):#查找最后一条数据
        sql = "SELECT * FROM {} ORDER BY id DESC LIMIT 1".format(table_name)
        try:
            self.cursor.execute(sql)
            result = self.cursor.fetchone()
            return result
        except Exception as e:
            print(f"Error retrieving last record: {e}")
            return None
        
    def find_latest_complete_group(self,table_name):#返回值为列表（8，6），8个元素，每个元素为一个元组，每个元组有6个值，元组结构：id, timestap, node_mac, label, section, value
        
        # 查找具有8个section的最新label
        query = """
        SELECT label, COUNT(DISTINCT section) as section_count, MAX(timestamp) as latest_time
        FROM {}
        GROUP BY label
        HAVING section_count = 8
        ORDER BY latest_time DESC
        LIMIT 1
        """.format(table_name)
        self.cursor.execute(query)
        result = self.cursor.fetchone()
        
        if not result:
            return None  # 没有完整数据
        

        label = result[0]
        
        # 获取该label的完整数据
        query_data = """
        SELECT id, timestamp, node_mac, label, section, value
        FROM {}
        WHERE label = %s
        ORDER BY section
        """.format(table_name)
        self.cursor.execute(query_data, (label,))
        data = self.cursor.fetchall()
        # print(len(data[0][5]))
        return data

    def delete_device(self, table_name):#删除设备数据
        return

    def close(self):#关闭数据库连接
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

        

if __name__ == "__main__":
    db = DatabaseOperate(host='111.0.75.198', port='48132',user='znzz', password='Password123!',database='znzz')
    # m=db.get_last_record('end1_mes')
    # s=db.get_last_record('end1_scada')

    # db.create_table('end1_mes')
    # db.create_table('end1_scada')
    # db.create_table('end1_sensor')
    # db.create_table('end1_features')
    # db.insert_mes_data(table_name='end1_mes', mac='7a:9f', data='[1,2,3,4,5]')

    # db.create_table('end2_mes')
    # db.create_table('end2_scada')
    # db.create_table('end2_sensor')
    # db.create_table('end2_features')

    # db.create_table('end3_mes')
    # db.create_table('end3_scada')
    # db.create_table('end3_sensor')
    # db.create_table('end3_features')

    # db.create_table('end4_mes')
    # db.create_table('end4_scada')
    # db.create_table('end4_sensor')
    # db.create_table('end4_features')

    # db.create_table('end5_mes')
    # db.create_table('end5_scada')
    # db.create_table('end5_sensor')
    # db.create_table('end5_features')

    # db.create_table('end6_mes')
    # db.create_table('end6_scada')
    # db.create_table('end6_sensor')
    # db.create_table('end6_features')

    # db.create_table('end7_mes')
    # db.create_table('end7_scada')
    # db.create_table('end7_sensor')
    # db.create_table('end7_features')

    # db.create_table('end8_mes')
    # db.create_table('end8_scada')
    # db.create_table('end8_sensor')
    # db.create_table('end8_features')

    # db.create_table('end9_mes')
    # db.create_table('end9_scada')
    # db.create_table('end9_sensor')
    # db.create_table('end9_features')
    db.close()