from django import forms
import re


class Validate:

    def chinese_phone(self):
        pattern = r'^1[3-9]\d{9}$'
        if not re.match(pattern, self):
            raise forms.ValidationError('请输入有效的中国手机号码')

    def clean_error(self):
        if any(self.errors):
            # 错误信息字符串
            errors_text = self.errors.as_text()
            # 过滤换行符
            regex = re.compile(r'\n')
            errors_text = regex.sub('', errors_text)
            err_data = dict(
                code=1026,
                message=errors_text
            )
            raise forms.ValidationError(err_data)
        return
