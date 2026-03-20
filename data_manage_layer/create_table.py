#建立mysql中存储mes数据的表
import pymysql

def create_table(table_name):
    # 连接到MySQL数据库
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='password',
        database='znzz'
    )
    cursor = connection.cursor()
    # 创建表
    create_table_query = '''
    CREATE TABLE IF NOT EXISTS {} (
        id INT AUTO_INCREMENT PRIMARY KEY,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        node_name VARCHAR(255),
        value MEDIUMTEXT
    )'''.format(table_name)
    
    cursor.execute(create_table_query)
    try:
        connection.commit()
        print("表创建成功")
    except Exception as e:
        print(f"创建表时出错: {e}")
    finally:
        cursor.close()
        connection.close()

def insert_data(table_name, node_name, value):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='password',
        database='znzz'
    )
    cursor = connection.cursor()
    insert_query = '''
    INSERT INTO {} (node_name, value) VALUES (%s, %s)
    '''.format(table_name)
    try:
        cursor.execute(insert_query, (node_name, value))
        connection.commit()
        print("数据插入成功")
    except Exception as e:
        print(f"插入数据时出错: {e}")
    finally:
        cursor.close()
        connection.close()

def delete_data(table_name, record_id):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='password',
        database='znzz'
    )
    cursor = connection.cursor()
    delete_query = '''
    DELETE FROM {} WHERE id = %s
    '''.format(table_name)
    try:
        cursor.execute(delete_query, (record_id,))
        connection.commit()
        print("数据删除成功")
    except Exception as e:
        print(f"删除数据时出错: {e}")
    finally:
        cursor.close()
        connection.close()

def get_last_record(table_name):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='password',
        database='znzz'
    )
    cursor = connection.cursor()
    select_query = '''
    SELECT * FROM {} ORDER BY id DESC LIMIT 1
    '''.format(table_name)
    try:
        cursor.execute(select_query)
        record = cursor.fetchone()
        return record
    except Exception as e:
        print(f"获取最后一条数据时出错: {e}")
        return None
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    #目前直接建表mes，scada，senor，features用于存储不同类型的数据；删除只保留接口供后续开发，后续考虑定期自动清理；暂不提供5的查询功能但保留接口，如果需要，该功能应在4的基础上改
    input_table_name = input("请输入要进行的操作 : 1. 创建表 2. 插入数据 3. 删除数据 4. 获取表的最后一条数据 5. 查询数据: ")
    if input_table_name == '1':
        table_name = input("请输入表名: ")
        create_table(table_name)
    elif input_table_name == '2':
        table_name = input("请输入表名: ")
        node_name = input("请输入节点名称: ")
        value = input("请输入值: ")
        insert_data(table_name, node_name, value)
    elif input_table_name == '3':
        table_name = input("请输入表名: ")
        record_id = int(input("请输入要删除的记录ID: "))
        delete_data(table_name, record_id)
    elif input_table_name == '4':
        table_name = input("请输入表名: ")
        record = get_last_record(table_name)
        if record:
            print(f"最后一条记录: {record}")
        else:
            print("没有记录或获取记录时出错。")
    elif input_table_name == '5':
        print("查询功能暂未实现。")
