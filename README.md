# 🖥️ InterestPilot-HP数据采集项目

该项目用于从 **HP官网** 采集 **产品信息** 和 **知识库文章**，包含两个主要模块：  
📊 产品数据采集 · 📚 知识库文章采集 
## 🔗数据来源
* [📊HP产品商城](https://www.hpstore.cn/)
* [📚知识库文章](https://h30471.www3.hp.com/t5/tkb/communitypage)

---

## 📂 项目结构

```bash
├── docs/                   # 项目输出文档目录
├── hp_products.py          # HP商城产品数据采集脚本
├── Q&A Knowledge.py        # HP知识库文章采集脚本
└── README.md               # 项目说明文档
```

---

## 🔧 功能模块

### 1️⃣ HP产品数据采集 (`hp_products.py`)

从 **HP官方商城** 采集四类产品信息：

- 💻 笔记本电脑
- 🖥️ 台式机
- 🖨️ 打印机
- 📺 显示器

**运行流程**
![hp_products_运行流程.png](hp_products_%E8%BF%90%E8%A1%8C%E6%B5%81%E7%A8%8B.png)

**主要功能：**  
✅ 自动获取产品分类的总页数  
✅ 遍历所有页面采集产品数据  
✅ 提取产品标题、链接、图片、价格和特性等信息  
✅ 生成结构化的 **Markdown 格式输出文件**

**输出示例：**

```markdown
## ✅ 产品名称：HP EliteBook 840 G9 Notebook PC
- **SKU**: 8A888PA
- **官方链接**: [HP商城](https://www.hpstore.cn/...)
- **产品图片**: ![产品图片](图片链接)
- **产品价格**: ¥8,999.00
- **产品类型**: 笔记本电脑
- **Tag**: 第12代英特尔®酷睿™;14英寸;16GB内存;512GB固态硬盘
```

---

### 2️⃣ 知识库文章采集 (`Q&A Knowledge.py`)

采集 **HP知识库文章**，包括：

- 💻 笔记本知识库
- 🖨️ 打印机知识库
- 🎮 游戏设备知识库
- 🖥️ 台式机知识库

**运行流程**
![Q&A Knowledge_运行流程.png](Q%26A%20Knowledge_%E8%BF%90%E8%A1%8C%E6%B5%81%E7%A8%8B.png)

**主要功能：**  
✅ 自动收集所配置的产品分类的所有知识库分类的文章URL  
✅ 爬取文章内容并转换为 **Markdown 格式**  
✅ 保留原始文章标题和来源链接  
✅ 生成统一的 **知识库文档**

**输出示例：**
![img.png](知识库文章采集示例.png)
---

## 🚀 使用方法

### 🔹 安装依赖

```bash
pip install requests beautifulsoup4 markdownify
```

### 🔹 运行脚本

1. 采集 HP 产品数据：

```bash
python hp_products.py
```

输出文件：`hp_products.md`

2. 采集 HP 知识库文章：

```bash
python "Q&A Knowledge.py"
```

输出文件：`Q&A Knowledge base.md`

---

## 📑 输出文件

- 📄 `hp_products.md`：包含所有 HP 产品信息
- 📄 `Q&A Knowledge base.md`：包含所有知识库文章内容

---

## 📦 依赖库

- `requests`：HTTP请求库
- `beautifulsoup4`：HTML解析库
- `markdownify`：HTML → Markdown 转换工具

---

## 📘 文件说明

### 📄 `Q&A Knowledge.py`

📚 批量采集 **HP知识库文章内容** → 转换为 Markdown。

### 📄 `hp_products.py`

🖥️ 批量采集 **HP商城产品信息**（笔记本、台式机、打印机、显示器）。

---

📌 本项目适合：**数据收集 · 内容分析 · 本地知识库构建**
