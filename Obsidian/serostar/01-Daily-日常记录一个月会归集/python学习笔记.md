[[欢迎]]
# 虚拟环境创建（只需一次）
```

python3 -m venv .venv

# 激活
source .venv/bin/activate        # macOS / Linux
# 或
.\.venv\Scripts\activate         # Windows PowerShell
# 或
.\.venv\Scripts\activate.bat     # Windows CMD

# 退出
deactivate

```
#虚拟环境
框架和库一般都下载在各个项目文件夹里面，互不干扰

[[2026-12]]
## 跟着《Flask入门教程》学习
- linux上的文件夹路径
	`/home/serostar/桌面/flask_learn`
- 远程仓库地址
	`git@github.com:testyouaa/flask.git`
- 用的虚拟环境
# Flask框架笔记
https://flask-zh.readthedocs.io/tutorial/layout/ 官方的flask 教材 ，做一个博客。 #flask 
### 提交表单步骤
```python

<form action="http://127.0.0.1:5000/login" method="post">
# 在**.py文件里面监听login页面
from flask import Flask, request

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    diary_date = request.form['date']   # 拿到表单里的用户名
    diary_note = request.form['note']   # 拿到密码
    print(f"日期：{diary_date}，日记内容：{diary_note}")  # 打印出来
    return "提交成功！"

if __name__ == '__main__':
    app.run()
```
