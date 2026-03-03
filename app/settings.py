"""
Django演示项目设置。
由“django-admin-startproject”使用django 4.2.4生成。

有关此文件的详细信息，请参阅
https://docs.djangoproject.com/en/4.2/topics/settings/

有关设置及其值的完整列表，请参阅
https://docs.djangoproject.com/en/4.2/ref/settings/
"""

import os

from pathlib import Path

# 在项目内部构建路径，如下所示：BASE_DIR/“subdir”。
BASE_DIR = Path(__file__).resolve().parent.parent

# 快速启动开发设置-不适合生产
# 请参阅https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/

# 安全警告：对生产中使用的密钥保密！
SECRET_KEY = 'django-insecure-v6z!p=wr@4j#xdst^u#g3!=ben1%cj_vc6y5&h6!8i_rh-8e^_'

# 安全警告：不要在生产中打开调试的情况下运行！
DEBUG = True

ALLOWED_HOSTS = ["*"]

# 应用程序定义

INSTALLED_APPS = [
    # 'django.contrib.admin',
    # 'django.contrib.auth',
    # 'django.contrib.contenttypes',
    # 'django.contrib.sessions',
    # 'django.contrib.messages',
    # 'django.contrib.staticfiles',
    'rest_framework',
    'app'
]

MIDDLEWARE = [
    'app.base.middleware.ExceptionHandle.Render',  # 全局异常处理
    # 'django.middleware.security.SecurityMiddleware',
    # 'django.contrib.sessions.middleware.SessionMiddleware',
    # 'django.middleware.common.CommonMiddleware',
    # 'django.middleware.csrf.CsrfViewMiddleware',
    # 'django.contrib.auth.middleware.AuthenticationMiddleware',
    # 'django.contrib.messages.middleware.MessageMiddleware',
    # 'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'app.routes'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'app.templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'app.wsgi.application'

# 数据库
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    # 'default': {
    #     'ENGINE': 'django.db.backends.sqlite3',
    #     'NAME': BASE_DIR / 'db.sqlite3',
    # }

    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'django_db',  # 你的数据库名称 数据库需要自己提前建好
        'USER': 'root',  # 你的数据库用户名
        'PASSWORD': 'root',  # 你的数据库密码
        'HOST': '',  # 你的数据库主机，留空默认为localhost
        'PORT': '3306',  # 你的数据库端口
        'OPTIONS': {
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
        }
    }
}

# 密码验证
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-密码验证器

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# 国际化
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_L10N = True
USE_TZ = False

# 静态文件（CSS、JavaScript、图像）
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'app/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, STATIC_URL)]

# 默认主键字段类型
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-自动字段

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

REST_FRAMEWORK = {
    # Use Django's standard `django.contrib.auth` permissions,
    # or allow read-only access for unauthenticated users.
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.DjangoModelPermissionsOrAnonReadOnly'
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20
}
