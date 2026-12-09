#写入软件更新记录用，并且读取
import json
import os 
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__)) #绝对路径写法要记住
json_file_path = os.path.join(SCRIPT_DIR, "update.json")
#print('更新记录文件路径：',json_file_path)

update_list={
    "version":"1.0.5",
    "date":"2026-05-04",
    "description":"和棠棠到图书光写作业，修改下bug。"
}
        

def read_json():
    if not os.path.exists(json_file_path):
        with open(json_file_path,'w',encoding='utf-8') as f:
            json.dump(update_list,f,ensure_ascii=False,indent=4)
            
    with open(json_file_path,'r',encoding='utf-8') as f:
        data=json.load(f)
        return data

def write_json(data):
    old_update_json=read_json()
    old_update_json['update_list'].append(data)
    with open(json_file_path,'w',encoding='utf-8') as f:
        json.dump(old_update_json,f,ensure_ascii=False,indent=4)    

    print('写入成功！')




def show_log():
    log_json=read_json()
    log_json_list=log_json['update_list']
    log_test=log_json['test']
    for logs in log_json_list:
        print(f"版本：{logs['version']}，日期：{logs['date']}，描述：{logs['description']}")
        print('-----------------')
    print('测试列表：',log_test)
#     for test in log_test:
#         print(test)
# #########
#下面文件在更新软件时候手动运行，写入更新记录，运行完了要注释掉
#write_json(update_list)

#show_log() #读取log
#############

