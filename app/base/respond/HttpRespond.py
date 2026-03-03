from django import http


# 新增数据结果返回
def save(data) -> object:
    return respond(data, 202)


# 更新数据结果返回
def update(data) -> object:
    return respond(data, 203)


# 删除数据结果返回
def delete(data) -> object:
    return respond(data, 204)


# 输出单行数组
def read(data) -> object:
    return respond(data, 200)


# 输出多行数组
def index(data, metas) -> object:
    return respond_collect(data, metas, 200)


# 一般输出
def respond(data, status_code=200) -> object:
    res_data = None
    if data is not None:
        if isinstance(data, object) and not isinstance(data, dict):
            print("data::", data)  #
            res_data = data
        else:
            res_data = data
    respond_tmp = dict()
    respond_tmp["code"] = 0
    respond_tmp["message"] = "success"
    respond_tmp["data"] = res_data
    respond_tmp["meta"] = None
    respond_obj = http.JsonResponse(respond_tmp, safe=False)
    respond_obj.status_code = status_code

    return respond_obj


# 多行输出+meta
def respond_collect(data, metas, status_code=200) -> object:
    res_data = None
    if data is not None:
        if isinstance(data, object) and not isinstance(data, dict):
            list_data = list()
            for obj in data:
                list_data.append(obj)
            res_data = list_data
        else:
            res_data = data

    respond_tmp = dict()
    respond_tmp["code"] = 0
    respond_tmp["message"] = "success"
    respond_tmp["data"] = res_data
    respond_tmp["meta"] = metas
    respond_obj = http.JsonResponse(respond_tmp, safe=False)
    respond_obj.status_code = status_code

    return respond_obj
