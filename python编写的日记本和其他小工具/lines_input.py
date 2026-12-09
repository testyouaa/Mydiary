# #测试tools模块中的input_lines函数，并记录日志
# import tools as t
# from login_regiester.Student_Information_System import main_sty_inf

# # print(' 这是一个测试logging调用的app')
# # logging.info(' 这是一个测试logging调用的app')
# # logging.error('这是一个测试日志记录的严重错误消息')
# # logging.warning('这是一个测试日志记录的警告')
# # user_input=t.input_lines()
# # print(user_input)
# # logging.info(f'用户输入的内容是：\n{user_input}')   

#练习json转class
import json

class Student():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def t_dict(self):
        return {'names':self.name,'age':self.age}

s=Student('张三',18)
s1=Student('李四',20)
s2=Student('王五',22)
s3=Student('赵六',24)
s4=Student('王二',26)

dic=[]
students=[s,s1,s2,s3,s4]
for stu in students:
    dic.append(stu.__dict__)
print('学生信息列表：',dic)
for i in dic:
    print('学生姓名：',i['name'],'  学生年龄：',i['age'])
print('类里面的__dict__是字典类型',type(s.__dict__),'====')
stu_dicts=[stu.__dict__ for stu in students]
#stu_dicts=json.dumps(stu_dicts,ensure_ascii=False,indent=4)
#print('类型是：',type(stu_dicts))
with open('students.json','w',encoding='utf-8') as f:
    json.dump(stu_dicts,f,ensure_ascii=False,indent=4)

#读取json文件
with open('students.json','r',encoding='utf-8') as f:
    stu_dics=json.load(f)

for stu in stu_dics:
    print('name:',stu['name'],'  年龄：',stu['age'])