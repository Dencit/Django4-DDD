from pathlib import Path

# 在项目内部构建路径，如下所示：BASE_DIR/“subdir”。
BASE_DIR = Path(__file__).resolve().parent.parent

# 安全警告：不要在生产中打开调试的情况下运行！
DEBUG = True

# 应用程序定义
INSTALLED_APPS = [
    'db'
]

# 数据库
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'django_db',  # 你的数据库名称 数据库需要自己提前建好
        'USER': 'root',  # 你的数据库用户名
        'PASSWORD': 'root',  # 你的数据库密码
        'HOST': '',  # 你的数据库主机，留空默认为localhost
        'PORT': '3306',  # 你的数据库端口
        'OPTIONS': {
            "init_command": "SET default_storage_engine=INNODB",
        }
    }
}

# 默认主键字段类型
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-自动字段
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
