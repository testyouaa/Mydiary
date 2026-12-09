#练习json读写
#可以多次复用的json文件读写，把新版本数据写入文件，同时保留旧数据
#insert_update变量存储要新增的内容，每次调用时候把这个变量写入文件中
#新使用时候，文件不存在，创建新文件
import json
from pathlib import Path
file_path=Path(__file__).parent/'test_update_history.json'
print(file_path)

insert_update={
    'banben':'1.0.5',
    'update_time':'2026-05-16',
    'update_content':'精简了下，直接用列表存储了' }


def open_file(file_path):
    try:
        with open (file_path,'r',encoding='utf-8') as f:
            old_update=json.load(f)
            return old_update
    except FileNotFoundError:
        print('文件不存在，将创建新文件。')
        #创建新文件
        with open(file_path,'w',encoding='utf-8') as f:
            f.write('[]')
            print('新文件创建成功')
            old_update=[]
        return old_update
def write_json(json_data,file_path):
    old_update=[]
    old_update=open_file(file_path)
    old_update.append(json_data)
    with open(file_path,'w',encoding='utf-8') as f:
        json.dump(old_update,f,ensure_ascii=False, indent=4)
    print('写入成功')
#定义文件路径

#定义要新增的内容，每次调用时候把这个变量写入文件中
#write_json(insert_update,file_path)


def read_json(file_path):
    json_data=open_file(file_path)
    
    for item in json_data:
        print(f"版本：{item['banben']}, 时间：{item['update_time']}, 内容：{item['update_content']}")


read_json(file_path)
