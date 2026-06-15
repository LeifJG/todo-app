# 📋 Todo App

一个简单美观的待办事项管理应用。

## 技术栈

- **后端:** FastAPI (Python)
- **前端:** Jinja2 模板 + 纯 CSS
- **数据库:** SQLite（无需额外安装）

## 快速启动

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动服务
python main.py

# 3. 打开浏览器访问
# http://localhost:8000
```

## 功能

- ✅ 添加待办事项
- ✅ 标记完成/未完成
- ✅ 删除事项
- ✅ 一键清除已完成
- ✅ 自动统计（总数、已完成、待完成）
- ✅ 数据持久化（SQLite）

## 项目结构

```
todo-app/
├── main.py           # 主程序
├── requirements.txt  # 依赖清单
├── templates/        # HTML 模板
│   ├── base.html
│   └── index.html
├── static/
│   └── style.css     # 样式文件
└── README.md         # 本文件
```
