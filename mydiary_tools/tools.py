## 工具函数包
#@author: serostar
#@date: 2026-05-07
#@description: 这是一个工具函数包，包含一些常用的函数，如登录和注册系统等。
#@version: 1.0
import re
import logging
from pathlib import Path
import datetime
import json

file_path=Path(__file__).parent.resolve()#获取文件所在目录，通用
log_file_path=file_path/'run.log'#日志文件路径

## 日志模块和设置
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        filename=log_file_path,  # 日志保存到文件
        encoding='utf-8'
    )

    return logging




#处理用户输入的多行内容有回车的情况
#返回值为一个字符串，每个行之间用\n分隔

def input_lines(user_prompt='请输入内容：\n单独一行输入 ‘end’ 结束输入'):#接受用户的输入，可以输入回车，以\n end 结束输入
  lines=[]
  print(user_prompt)
  while True:
      line=input()
      if line=='end':
          break
      lines.append(line)
  lines='\n'.join(lines)
  return lines
if __name__ =='__main__':
    setup_logging()
    logging.info(f'用户登录')


   
def get_date_time():
    """
    函数功能：获取用户输入的合法日期（MM-DD）和时间（hh:mm）
    时间不输入则默认 12:00
    返回：拼接好的 日期时间字符串
    """
    while True:
        user_date = input("请输入日期（MM-DD）直接回车默认当前时间日期：\n")
        if user_date=='':
            return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pattern=r"^(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$"
        if re.match(pattern, user_date,re.X):
            #print(user_date)
            break
        else:
            print("❌ 错误！必须是：MM-DD，且日期真实有效\n")
            continue
            # 开启忽略空格+多行模式（方便看懂）
    while True:
        user_time=input("请输入时间(hh-mm)直接回车默认12:00：")
        if user_time=='':
            user_time='12:00'
            break
        else:
            pattern=r"^\d{2}-\d{2}$"
            if re.match(pattern, user_time,re.X):
                #print(user_time)
                break
            else:
                print("❌ 错误！必须是：hh:mm，且时间真实有效\n")
                continue
    user_date='2026-'+user_date+' '+user_time
    return user_date
if __name__ =='__main__':
    #get_date_time()
    print(get_date_time())
