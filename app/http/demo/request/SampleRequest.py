import re

from django import forms
from django.core.validators import RegexValidator
from app.base.validate.BaseValidate import Validate as Val


class Check(Val):

    def save_scene(self):
        validate = SaveScene(self)
        Val.clean_error(validate)
        return validate.cleaned_data

    def update_scene(self):
        validate = UpdateScene(self)
        Val.clean_error(validate)
        return validate.cleaned_data


# 新增场景
class SaveScene(forms.Form):
    name = forms.CharField(validators=[], min_length=0, max_length=50, required=False)
    mobile = forms.CharField(validators=[Val.chinese_phone], min_length=0, max_length=30,
                             required=True)
    sex = forms.IntegerField(required=True)


# 更新场景
class UpdateScene(forms.Form):
    id = forms.IntegerField(required=False)
    name = forms.CharField(max_length=50, required=False)
    mobile = forms.CharField(max_length=30, required=False)
    photo = forms.CharField(max_length=200, required=False)
    sex = forms.IntegerField(required=False)
    type = forms.IntegerField(required=False)
    status = forms.IntegerField(required=False)


# 默认场景
class DefScene(forms.Form):
    id = forms.IntegerField(validators=[], required=False)

    name = forms.CharField(initial="", validators=[], min_length=0, max_length=50, required=False)
    mobile = forms.CharField(initial="", validators=[Val.chinese_phone], min_length=0, max_length=30,
                             required=False)
    photo = forms.CharField(initial="", validators=[], min_length=0, max_length=200, required=False)

    sex = forms.IntegerField(initial=0, validators=[], required=False)
    type = forms.IntegerField(initial=0, validators=[], required=False)
    status = forms.IntegerField(initial=0, validators=[], required=False)

    created_at = forms.DateTimeField(input_formats=None, required=False)
    updated_at = forms.DateTimeField(input_formats=None, required=False)
    deleted_at = forms.DateTimeField(input_formats=None, required=False)

    # 局部钩子
    def clean_name(self):
        return

    # 全局钩子
    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data
