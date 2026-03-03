from django.db import models
from django.utils import timezone


# https://docs.djangoproject.com/zh-hans/4.2/topics/db/managers/

class UserQuerySet(models.QuerySet):
    def with_trashed(self):
        return self.filter(deleted_at=None)  # 只要 未软删除

    def only_trashed(self):
        return self.exclude(deleted_at=None)  # 只要 软删除


# https://docs.djangoproject.com/zh-hans/4.2/ref/models/instances/

class User(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')
    role = models.CharField(max_length=255, verbose_name='用户角色: user,admin')
    name = models.CharField(max_length=255, verbose_name='用户姓名')
    nick_name = models.CharField(max_length=255, verbose_name='用户昵称')
    avatar = models.CharField(max_length=255, verbose_name='用户头像')
    sex = models.PositiveSmallIntegerField(default=0, verbose_name='性别: 0未知, 1男, 2女')
    mobile = models.CharField(max_length=30, verbose_name='绑定手机')
    pass_word = models.CharField(max_length=30, verbose_name='密码')
    client_driver = models.TextField(max_length=65535, verbose_name='密码')
    client_type = models.PositiveSmallIntegerField(default=0, verbose_name='客户端类型:0未知,1-WEB,2-WEP,3-APP')
    lat = models.DecimalField(max_digits=10, decimal_places=6, default=0.000000, verbose_name='坐标:纬度')
    lng = models.DecimalField(max_digits=10, decimal_places=6, default=0.000000, verbose_name='坐标:经度')
    status = models.PositiveSmallIntegerField(default=0, verbose_name='状态:0未知,1-未启用,2-已启用')
    on_line_time = models.DateTimeField(verbose_name='登录时间')
    off_line_time = models.DateTimeField(verbose_name='登出时间')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间|注册时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    deleted_at = models.DateTimeField(default=None, verbose_name='删除时间')

    # 默认方法集合
    objects = UserQuerySet.as_manager()

    class Meta:
        db_table = 'users'
        verbose_name = '模板表'

    def clean(self):
        return
