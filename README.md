# Local Postman

本地 API 测试工具，无需安装 Postman 即可进行 HTTP 请求测试。

## 启动命令

```bash
cd d:\data\JetBrains\ai\postman

# 使用虚拟环境启动
.\venv\Scripts\python.exe app.py
```

或者如果使用全局 Python：

```bash
cd d:\data\JetBrains\ai\postman
python app.py
```

启动后访问：**http://127.0.0.1:5000/**

## 功能特性

- **HTTP 方法支持**：GET、POST、PUT、DELETE、PATCH、HEAD、OPTIONS
- **Query Params**：可视化管理 URL 参数
- **Headers**：自定义请求头
- **Body 类型**：None、JSON、Form Data、Raw Text
- **响应展示**：自动格式化 JSON、查看响应头
- **历史记录**：自动保存最近 50 条请求
- **收藏夹**：保存常用请求集合

## 项目结构

```
postman/
├── app.py              # Flask 后端服务
├── templates/
│   └── index.html      # 前端界面
├── package.json        # 项目配置
└── venv/               # Python 虚拟环境
```

## 技术栈

- **后端**：Flask + Python
- **前端**：原生 HTML/CSS/JavaScript
- **HTTP 客户端**：requests 库