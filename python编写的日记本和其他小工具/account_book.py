'''
这是一个简单的账本程序，用于记录个人的收入和支出。20260-04-26
'''
import sqlite3
import datetime
import datetime
import os
import log_json


account_book_path='account_book.db'
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__)) #绝对路径写法要记住
account_book_path = os.path.join(SCRIPT_DIR, "account_book.db")
#print('账本数据库路径：',account_book_path)
class AccountBook:
    tag=['支出','收入']
    cates = ["餐饮","交通","购物","娱乐","日用","医疗","通讯","住房","教育",'父母',"其他"]
    
    def __init__(self):
        self.db=sqlite3.connect(account_book_path)
        self.cursor=self.db.cursor()
        try:
            self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS bill (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dt TEXT,
                tag TEXT,
                cate TEXT,
                money REAL,
                note TEXT
            )
            ''')
            self.db.commit()
        except sqlite3.Error as e:
            print(f"数据库错误: {e}")
    @staticmethod
    def get_data_time():
        return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    def cursor_execute(self,sql,params):#数据库操作函数，所有操作都在这里
        self.cursor.execute(sql,params)
        if sql.strip().upper().startswith("SELECT"):#判断是否查询，如果是查询就不进行commit
            return self.cursor.fetchall()
        self.db.commit()
        return []    #增删改返回空列表
    
    def show_bill(self):
        sql='select * from bill'
        rows=self.cursor_execute(sql,())
        if rows:
            print('账单列表：')
            #rows=list(rows)
            print('ID','日期               ','类型','分类','金额   ','备注')
            for row in rows:
                print(row[0],row[1],row[2],row[3],row[4],row[5])
        else:
            print('暂无账单记录')       
    def create_bill(self):
        print('创建账单\n')
        self.bill_time=self.get_data_time()
        self.tag='支出'#默认类别是支出
        print('请选择支出类型:')
        for i  in range(len(self.cates)):
            print(i,'-',self.cates[i])
        self.num=get_user_input_selection()
        while True:
             if self.num<len(self.cates):
                 self.cate=self.cates[self.num]
                 break
             else:
                 print('超出范围,请重新选择\n')
                 self.num=get_user_input_selection()
        self.money=float(input('请输入金额：'))
        self.note=input('请输入备注：')
        sql='''insert into bill (dt,tag,cate,money,note) values(?,?,?,?,?)'''
        self.cursor_execute(sql,(self.bill_time,self.tag,self.cate,self.money,self.note))#调用，之前写错了，写成self.cursor.execute()
        print('创建成功')
    
    def del_bill(self):
        
        print('删除账单,请输入要删除的记录编号：\n************************')
        self.show_bill()
        print('*********************')
        num=get_user_input_selection()
        sql = "DELETE FROM bill WHERE id = ?"
        self.cursor_execute(sql,(num,))
   
    def update_bill(self):
        print('更新账单')
        print('请输入要修改的账单编号')
        self.show_bill()
        num=get_user_input_selection()
        if not num:
            print('输入错误，请输入一个有效的账单编号')
            return
        sql="select * from bill where id=?"
        rows=self.cursor_execute(sql,(num,))
        print(rows[0])#展示要修改的记录
        data=rows[0][1]#时间不变
        cate=rows[0][3]#分类
        bill_id=rows[0][0]
        print('请选择支出类型:')
        for i  in range(len(self.cates)):
            print(i,'-',self.cates[i])
        num=get_user_input_selection()
        while True:
             if num<len(self.cates):
                 cate=self.cates[num]
                 break
             else:
                 print('超出范围,请重新选择\n')
                 num=get_user_input_selection()
        money=float(input('请输入金额：'))
        note=input('请输入备注：')
        #  SQLite 标准更新语句
        sql = "UPDATE bill SET cate=? ,money=?, note=? WHERE id=?"
        self.cursor_execute(sql, (cate,money, note, bill_id))
        print(f" ID {bill_id} 更新成功！")
        
    def get_bill(self):
        print('查询账单,请输入要查询的关键词\n********************\n')
        key_word=input()
        sql= "SELECT * FROM bill WHERE cate LIKE ? OR note LIKE ?"
        rows=self.cursor_execute(sql,(f"%{key_word}%",f"%{key_word}%"))
        for row in rows:
            if not row:
                print('没有要查询的记录')
                return 
            print(row)
        
        
        
    
    def sum_bill(self):
        print('汇总消费支出')
        sql='select * from bill'
        rows=self.cursor_execute(sql,())
        total=0
        for row in rows:
            total+=row[4]
        return total
    def close(self):
        self.cursor.close()
        self.db.close()
    
   
    def run(self):
    
        while True:
            print('1.创建账单')
            print('2.删除账单')
            print('3.更新账单')
            print('4.查询账单')
            print('5.显示所有账单')
            print('6.统计账单')
            print('7.更新记录')
            print('0.退出') 

            selection=get_user_input_selection()
            if selection is None:
                continue
            if selection==1:
                self.create_bill()
            elif selection==2:
                self.del_bill()
            elif selection==3:
                self.update_bill()
            elif selection==4:
                self.get_bill() 
            elif selection==5:
                self.show_bill()
            elif selection==6:
                print('总花费为：',self.sum_bill(),'元')
            elif selection==7:
                print('更新记录')
                log_json.show_log()   
            elif selection==0:
                print('感谢使用，下次再见！')
                self.close()
                break
            else:
                print("输入错误，请输入1-7之间的数字。")
def get_user_input_selection():
    user_input: str = input("请输入阿拉伯数字：✅ ")
    try:
        selection=int(user_input)
        return selection
    except ValueError as e:
        print("\n输入错误，请输入一个有效的阿拉伯数字。\n=====================\n")
        return None
    # 加在 AccountBook 类的最后面
 
def main():
    your_account_book=AccountBook()
    your_account_book.run()
if __name__=='__main__':           
    main()
