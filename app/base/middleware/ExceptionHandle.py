from django.utils.deprecation import MiddlewareMixin
from django.http import HttpResponse, JsonResponse
import re


class Render(MiddlewareMixin):
    # 程序初始化
    def __init__(self, get_response):
        super().__init__(get_response)
        self.get_response = get_response

    # 程序执行
    def __call__(self, request):
        response = self.get_response(request)

        print("APP REQUEST::", request)
        print('APP IP:', request.META.get('REMOTE_ADDR'))
        print('APP URL:', request.get_full_path())

        # 过滤换行符
        regex = re.compile(r'\r\n')
        resp = regex.sub('', response.serialize().decode("utf-8"))
        print("APP RESPONSE::", resp)

        return response

    # 在视图之前执行
    def process_request(self, request):
        return

    # 基于请求响应 在视图之后
    def process_response(self, request, response):
        return

    # 在视图之前执行 顺序执行
    def process_view(self, request, view_func, view_args, view_kwargs):
        return

    # 引发错误 才会触发这个方法
    def process_exception(self, request, exception):
        args = exception.args
        print("APP EXCEPTION TYPE::", type(args))  #
        args_str = ', '.join(str(arg) for arg in args)
        print("APP EXCEPTION::", args_str)
        respond_obj = JsonResponse(args_str, safe=False)
        respond_obj.status_code = 400
        return respond_obj
