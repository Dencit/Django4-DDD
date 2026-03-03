from app.base.respond import HttpRespond
from app.http.demo.request import SampleRequest
from app.http.demo.logic import SampleLogic


def save(request):
    # 输入
    request_input = request.POST.dict()

    # 验证拦截
    validate = SampleRequest.Check.save_scene(request_input)
    # 业务逻辑
    data = SampleLogic.save(request_input)

    # 标准输出
    return HttpRespond.save(data)


def update(request, id):
    # 输入
    request_input = request.POST.dict()

    # 验证拦截
    validate = SampleRequest.Check.update_scene(request_input)

    # 业务逻辑
    data = SampleLogic.update(id, request_input)

    # 标准输出
    return HttpRespond.update(request_input)


def delete(request, id):
    # 输入
    request_input = request.POST.dict()

    # 业务逻辑
    data = SampleLogic.delete(id, request_input)

    # 标准输出
    return HttpRespond.delete(data)


def read(request):
    # 输入
    request_query = request.GET.dict()
    print("request_query::_time::", request_query.get("_time"))  #

    # 业务逻辑
    data = SampleLogic.read(request_query)

    # 标准输出
    return HttpRespond.read(data)


def index(request):
    # 输入
    request_query = request.GET.dict()
    print("request_query::_time::", request_query.get("_time"))  #

    # 业务逻辑
    data, metas = SampleLogic.index(request_query)

    # 标准输出
    return HttpRespond.index(data, metas)
