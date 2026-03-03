from django.db import models
from django.utils import timezone
from app.domain.user.entity import UserEntity


# https://docs.djangoproject.com/zh-hans/4.2/topics/db/managers/

class SampleQuerySet(models.QuerySet):
    # 只要 未软删除
    def with_trashed(self):
        return self.filter(deleted_at=None)  # 只要 未软删除

    # 只要 软删除
    def only_trashed(self):
        return self.exclude(deleted_at=None)

    # 调用子模型
    def user_set(self, id):
        return UserEntity.User.objects.get(id=id)

    # 调用子模型
    def users_set(self, id):
        return UserEntity.User.objects.all().filter(id=id)


# https://docs.djangoproject.com/zh-hans/4.2/ref/models/instances/

class Sample(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')
    name = models.CharField(max_length=50, verbose_name='用户昵称')
    mobile = models.CharField(max_length=30, verbose_name='绑定手机')
    photo = models.CharField(max_length=200, verbose_name='用户头像')
    sex = models.PositiveSmallIntegerField(default=0, verbose_name='性别: 0未知, 1男, 2女')
    type = models.PositiveSmallIntegerField(default=0, verbose_name='类型: 0未知, 1-否, 2-是')
    status = models.PositiveSmallIntegerField(default=0, verbose_name='状态: 1-否, 2-是')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间|注册时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    deleted_at = models.DateTimeField(default=None, verbose_name='删除时间')

    # user关联模型 一对一
    # user = models.ForeignKey(UserEntity.User, related_name='user', db_column='id', on_delete=models.DO_NOTHING)

    # 默认方法集合
    objects = SampleQuerySet.as_manager()

    class Meta:
        db_table = 'samples'
        verbose_name = '模板表'

    # def __str__(self):
    #     return self.name

    def clean(self):
        return
