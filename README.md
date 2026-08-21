# Django Personal Blog

一个使用 **Django + MySQL + Django Template + HTML/CSS** 搭建的简单个人博客项目。

该项目主要用于练习 Django 的核心开发流程，包括 Model、ORM、URL、View、Template、Admin、静态文件、媒体文件、分页和搜索等内容。

## 功能

### Blog

- Django Admin 后台管理
- 文章新增、修改和删除
- 文章分类
- 文章标签
- 文章封面图片上传
- 首页文章列表
- 文章详情页
- 分类筛选
- 文章分页
- 标题 / 正文搜索
- About 页面
- 公共导航栏
- Django Template 模板继承
- Context Processor 提供公共模板数据

### Bookstore

项目中还包含一个用于巩固 Django 基础的 `bookstore` App，实现：

- 书籍列表
- 书籍详情
- 作者与书籍的多对多关系
- URL 反向解析
- Django Template 模板继承

## 技术栈

- Python
- Django
- MySQL
- PyMySQL
- Pillow
- HTML
- CSS
- Django Template Language

## 项目结构

```text
myblog/
├── manage.py
├── myblog/                  # Django 项目配置
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── blog/                    # 博客 App
│   ├── migrations/
│   ├── templates/blog/
│   ├── admin.py
│   ├── context_processors.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── bookstore/               # Django 基础练习 App
│   ├── migrations/
│   ├── templates/bookstore/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   └── base.html
│
├── static/
│   └── css/
│
└── media/                   # 本地运行时上传的媒体文件（通常不提交）
```

## 本地运行

### 1. 克隆项目

```bash
git clone <your-repository-url>
cd <your-project-directory>
```

### 2. 创建并激活 Python 环境

可以使用 Conda：

```bash
conda create -n my_web python=3.10
conda activate my_web
```

也可以使用 Python 自带虚拟环境。

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 创建 MySQL 数据库

例如：

```sql
CREATE DATABASE myblog
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 5. 配置数据库

在本地配置 `settings.py` 中的数据库连接信息，或使用环境变量。

示例：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "myblog",
        "USER": "root",
        "PASSWORD": "<your-password>",
        "HOST": "localhost",
        "PORT": "3306",
    }
}
```


### 6. 执行数据库迁移

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. 创建管理员账号

```bash
python manage.py createsuperuser
```

### 8. 启动开发服务器

```bash
python manage.py runserver
```

浏览器访问：

```text
http://127.0.0.1:8000/
```

Django Admin：

```text
http://127.0.0.1:8000/admin/
```

Bookstore：

```text
http://127.0.0.1:8000/bookstore/
```

## Media 文件

文章封面通过 Django `ImageField` 上传。

本地开发时通常配置：

```python
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```

`media/` 目录属于运行时上传内容，通常应加入 `.gitignore`，而不是提交到 Git 仓库。

## Git 提交注意事项

建议不要提交以下内容：

```text
.env
media/
__pycache__/
*.pyc
.venv/
venv/
.idea/
.vscode/
```

Django 的 `migrations/` 文件应正常提交到 Git。

## 项目目的

这是一个以项目驱动方式完成的 Django 学习项目，重点不是实现复杂功能，而是掌握以下核心流程：

```text
Request
→ URL
→ View
→ ORM / Model
→ Template
→ Response
```

并理解 Django 在 Admin、模板继承、静态文件、媒体文件和数据库关系等方面的基本使用方式。

## License

仅用于学习与个人项目展示。
