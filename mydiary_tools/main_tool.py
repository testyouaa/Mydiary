
#""" 把自己写的两个程序放在一起 """
import diary
import account_book
import tools
""" 选中当前行 Ctrl+L """
""" 复制当前行用Alt、shift DOWN """
""" 删除当前行 Ctrl+shift+K"""
""" 多行注释用CTRL、SHIFT、A """
logging=tools.setup_logging()
logging.info(f'用户登录')
print('\n欢迎使用serostar写的小工具！')
while True:
    print('\n请选择软件功能：\n 1.记事本。\n 2.记账。\n 0.退出\n')
    choice=input('请输入您的选择：')
    if choice=='1':
        print('您选择了记事本! 请输入密码：')
        diary.main()
    elif choice=='2':
        print('您选择了记账')
        account_book.main()
    elif choice=='0':
        print('您选择了退出')
        logging.info(f'用户退出')
        break   

