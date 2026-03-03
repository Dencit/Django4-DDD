from django.db import models


# https://www.cnblogs.com/richardzgt/articles/9284214.html

class SampleModel(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, db_index=True, verbose_name='ID')
    name = models.CharField('用户昵称', max_length=50)
    mobile = models.CharField(max_length=30, verbose_name='绑定手机')
    photo = models.CharField(max_length=200, verbose_name='用户头像')
    sex = models.IntegerField(default=0, verbose_name='性别: 0未知, 1男, 2女')
    type = models.IntegerField(default=0, db_index=True, verbose_name='类型: 0未知, 1-否, 2-是')
    status = models.IntegerField(default=0, verbose_name='状态: 1-否, 2-是')
    amount = models.DecimalField(default=0, max_digits=10, decimal_places=2, verbose_name='余额')
    created_at = models.DateTimeField(null=False, auto_now_add=True, verbose_name='创建时间|注册时间')
    updated_at = models.DateTimeField(null=True, auto_now=True, verbose_name='更新时间')
    deleted_at = models.DateTimeField(null=True, verbose_name='删除时间')

    class Meta:
        db_table = 'samples'
        verbose_name = '模板表'
