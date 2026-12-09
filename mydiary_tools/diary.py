# 简单的日记本，2025年06月22日创建的代码，中间一直没修改输出格式，直到今天才修改了2026-03-27
#今天设置只读了 2026-04-03，因为同步几次有点乱，这个不准备修改了，留作记录用
#去掉了pyinputplus模块，自己写入输入函数，因为发现第一次运行时候这个模块会报错，把系统的一些字符当输入了
# 2026-04-04 新增软件更新记录功能logging模块应用
import sqlite3
import datetime
import textwrap
from pathlib import Path
import tools
from tools import get_date_time#用户设置日记时间
#from tools import setup_logging#用户输入选择
#import pyinputplus as pyip  #有时候运行时候会报错，所以注释掉了这个库，改用input函数来获取用户输入
db_path=Path(__file__).parent.resolve()/'mydiary.db'  #定义数据库路径，放在当前文件所在目录下
#print(f"数据库路径: {db_path}")
#db_path='mydiary.db'  #定义数据库
def get_user_input_selection():
    user_input = input("请输入阿拉伯数字：✅ ")
    try:
        selection=int(user_input)
        return selection
    except ValueError as e:
        print("\n输入错误，请输入一个有效的阿拉伯数字。\n=====================\n")
        return None
def input_lines(user_prompt='请输入日记内容：\nend 结束输入'):#接受用户的输入，可以输入回车，以\n end 结束输入
    lines=[]
    print(user_prompt)
    while True:
        line=input()
        if line=='end':
            break
        lines.append(line+'\n')
    return lines
def get_db_conn():#数据库连接函数，返回数据库连接对象
    conn=sqlite3.connect(db_path)
    cursor=conn.cursor()
    # 2. 确保数据表存在 (核心逻辑)
    # 使用 CREATE TABLE IF NOT EXISTS 保证幂等性
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS note (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            note TEXT NOT NULL,
            remark TEXT
        )
    ''')
        # 把更新记录表 也放在这里 ✅
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS update_conntent (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            conntent TEXT NOT NULL
        )
    ''')
    conn.commit()
    return conn
def run_db(sql,params=()):#操作数据库函数
    ''':param sql: SQL 语句
    :param params: 参数元组
    :return: 受影响的行数
    '''
    conn=get_db_conn()
    cursor=conn.cursor()
    try:
        cursor.execute(sql, params)
        conn.commit() # 增删改必须提交事务
        print(f"✅ 操作成功，影响行数: {cursor.rowcount}")
        return cursor.rowcount
    except Exception as e:
        print(f"❌ 更新出错: {e}")
        conn.rollback() # 出错回滚
        return 0
    finally:
        conn.close() # 操作完必须关闭连接
def insert_note():
    print('欢迎添加日记\n')    
    date=get_date_time()#获取用户输入的日期时间
    note=input_lines('请输入日记内容：\nend 结束输入')
    note='\n'.join(note)
    mark=input('请输入备注：可以为空\n')
    if len(note)<5:#输入少于5个字符不储存直接返回
        print('日记内容不能少于5个字符，请重新选择\n\n====================')
        return
    sql="INSERT INTO note (date, note, remark) VALUES (?, ?, ?)"#values('%s','%s','%s')'''%(date,note,mark)
    run_db(sql,(date,note,mark))
    print('数据插入成功')
    tools.setup_logging()
    tools.logging.info(f'用户添加日记记录，日期：{date}')   
def show_note():
    conn=get_db_conn()
    cursor=conn.cursor()
    sql='''select * from note'''
    cursor.execute(sql)
    rows = cursor.fetchall()
  # 美化输出格式
    print('\n' + '=' * 120)
    print('{:<5} {:<20} {:80} '.format('ID', '日期', '内容'))
    print('-' * 120)
    # 可根据你的终端宽度微调
    NOTE_MAX_WIDTH = 45   # 每行内容的最大字符数
    SEP_LINE = "=" * 120  # 底部分隔线

    for row in rows:
        id, date, note, remark = row
        remark = remark if remark else ''

        # 1. 先按用户输入的换行拆分段落，再自动折行
        note_paragraphs = note.splitlines()
        all_note_lines = []
        for para in note_paragraphs:
            if not para:  # 保留用户输入的空行
                all_note_lines.append('')
                continue
            # 对每段内容按宽度自动折行
            wrapped_lines = textwrap.wrap(para, width=NOTE_MAX_WIDTH)
            all_note_lines.extend(wrapped_lines)

        # 2. 打印首行：显示ID、日期、第一行内容、备注
        if all_note_lines:
            print(f"{id:<5} {date:<20} {all_note_lines[0]:<{NOTE_MAX_WIDTH}}  ")
        else:
            print(f"{id:<5} {date:<20} {'':<{NOTE_MAX_WIDTH}}  ")

        # 3. 打印后续行：对齐内容部分，空出ID和日期的位置
        for line in all_note_lines[1:]:
            print(f"{'':<5} {'':<20} {line:<{NOTE_MAX_WIDTH}}")

    # 4. 打印分隔线，区分不同日记，更清爽
    print(SEP_LINE)
    print(f"共 {len(rows)} 条日记记录")
    print(SEP_LINE)    
    cursor.close()
    conn.close()
    tools.setup_logging()
    tools.logging.info(f'用户查看日记记录')
#print('sqlite数据库操作app！')
def del_note():#定义删除函数
    show_note()
    print('请输入要删除的记录编号，以小写数字输入：')
    num=get_user_input_selection()
    if num is None:
        print("已取消操作")
        return  
    sql_delete = "DELETE FROM note WHERE id = ?"
    if run_db(sql_delete,(num,)):
        print('删除成功')
    else:
        print('删除失败')
    tools.setup_logging()
    tools.logging.info(f'用户删除日记记录，编号：{num}')
    
def query_note():#查找关键字函数，根据日期或内容查询
    show_note()
    print('请输入要查询的日期或内容：')
    keyword=input()
    conn=get_db_conn()
    cursor=conn.cursor()
    sql='''select * from note where date like ? or note like ?'''
    cursor.execute(sql, ('%' + keyword + '%', '%' + keyword + '%'))
    rows = cursor.fetchall()
    if rows:
        print('\n查询到的记录：')
        print('=' * 80)
        print('{:<5} {:<20} {:<40} {:<10}'.format('ID', '日期', '内容', '备注'))
        print('-' * 80)
        
        for row in rows:
            id, date, note, remark = row
            # 处理备注为空的情况
            remark = remark if remark else ' '
            
            # 处理长内容，自动换行
            if len(note) <= 96:
                # 内容较短，直接显示
                print('{:<5} {:<20} {:<40} {:<10}'.format(id, date, note, remark))
            else:
                # 内容较长，需要换行
                # 分割内容为多行，每行36个字符
                note_lines = []
                for i in range(0, len(note), 96):
                    note_lines.append(note[i:i+96])
                
                # 第一行显示完整信息
                print('{:<5} {:<20} {:<40} {:<10}'.format(id, date, note_lines[0], remark))
                
                # 后续行只显示内容，保持对齐
                for line in note_lines[1:]:
                    print('{:<5} {:<20} {:<40} {:<10}'.format('', '', line, ''))
        
        print('=' * 100)
        print(f'共 {len(rows)} 条查询结果')
        print('=' * 100 + '\n')
    else:
        print('未查询到相关记录')
    cursor.close()
    conn.close()
    tools.setup_logging()
    tools.logging.info(f'用户查询日记记录，关键词：{keyword}')
def update_note():#修改函数
    show_note()
    print('请输入要修改的记录编号，以小写数字输入：')
    note_id=get_user_input_selection()
    #print(note_id)
    sql='''select * from note where id=?'''
    conn=get_db_conn()
    cursor=conn.cursor()
    cursor.execute(sql,(note_id,))
    row = cursor.fetchone()
    if row:
        id, date, note, remark = row
        print('*'*80)
        print(f'当前记录：{id}, {date}, {note}, {remark}')
        print('*'*80)
        new_note=input_lines('请输入新的日记内容：\n end 结束输入')
        new_note='\n'.join(new_note)##将列表转换为字符串
        if new_note==[]:
            new_note=note  #如果用户直接回车就把原来内容存入不进行修改
        new_remark=input('请输入新的备注：可以为空\n')
        if new_remark==None:
            new_remark=remark  #如果用户直接回车就把原来备注存入不进行修改
        
        update_sql = '''update note set note=?, remark=? where id=?'''
        cursor.execute(update_sql, (new_note, new_remark,note_id))
        conn.commit()
        print('修改成功')
    else:
        print('未查询到相关记录')
    
    cursor.close()
    conn.close()
    tools.setup_logging()
    tools.logging.info(f'用户修改日记记录，编号：{note_id}')
def update_conntent():#更新内容函数
    conn=get_db_conn()
    cursor=conn.cursor()
    update_content=input_lines('请输入本次的修改内容：\n end 结束输入')
    update_content='\n'.join(update_content)
    formatted_time = datetime.datetime.now()
    date=formatted_time.strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
    INSERT INTO update_conntent (date, conntent) VALUES (?, ?)
''', (date, update_content))
    conn.commit()
    print('更新成功')
    tools.setup_logging()
    tools.logging.info(f'用户新增软件更新过程：{date}，{update_content}')
def show_update_conntent():#显示软件更新过程函数
    conn=get_db_conn()
    cursor=conn.cursor()
    cursor.execute('''
        SELECT * FROM update_conntent
    ''')
    rows = cursor.fetchall()
    if rows:
        print('\n\n软件更新过程：')
        for row in rows:
            id, date, conntent = row
            print(f'{date}: {conntent}')
    else:
        print('暂无软件更新过程')
    cursor.close()
    conn.close()
    print('====================\n')
    tools.setup_logging()
    tools.logging.info(f'用户查看软件更新过程')
def main():    
    #主程序开始，简单的输入密码保护
    #print('欢迎来到记事本！')
    a='asdf'#password
    if input()!=a:
        print('密码错误')
        exit()
    while True:
        print('1.录入数据')
        print('2.查看日记内容：')
        print('3.删除日记内容：')
        print('4.修改日记内容：')
        print('5.查询日记内容：')
        #print('666.新增软件更新过程：')
        print('777.显示软件更新过程：')
        print('0.退出')
        num=get_user_input_selection()
        if num==None:
            continue
        if num==1:
            insert_note() # type: ignore
        elif num==2:
            show_note()
        elif num==3:
            del_note()
        elif num==4:
            update_note()
        elif num==5:
            query_note()
        elif num==666:#彩蛋，新增软件更新过程，内容也存入数据库里面的update_conntent
            print('新增软件更新过程：')
            update_conntent()
        elif num==777:#彩蛋，显示软件更新过程，内容也存入数据库里面的update_conntent
            show_update_conntent()
        elif num==0:
            break
        else:
            print('输入错误，请重新输入')
if __name__ =='__main__':
    main()
