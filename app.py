#!/usr/bin/env python
"""Django用于管理任务的命令行实用程序。"""
import os
import sys


def main():
    """运行管理任务。"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
        "无法导入Django。你确定它已经安装并且"
        "在您的PYTHONPATH环境变量中可用？您有吗"
        "忘记激活虚拟环境了吗？"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()


# 教程
# https://blog.csdn.net/m0_51691302/article/details/124239706