#接收用户输入的JSON文件路径，读取文件内容并打印
import json
def read_json_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            print("JSON文件内容：")
            print(json.dumps(data, indent=4, ensure_ascii=False))
    except FileNotFoundError:
        print(f"错误：文件 '{file_path}' 未找到。")

if __name__ == "__main__":
    import sys
    #接收输入，分隔符可以是空格或逗号
    if len(sys.argv) < 2:
        print("请提供JSON文件路径，例如：python read_json.py C:/path/to/file.json")
        sys.exit(1)
    input_path = sys.argv[1]
    read_json_file(input_path)




















