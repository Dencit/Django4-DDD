from app.domain.demo.entity import SampleEntity
from app.domain.user.entity import UserEntity
from datetime import datetime
from django.db import models
from django.forms.models import model_to_dict
from django.core.serializers import serialize


def save(request_input) -> object:
    result = None

    sample_obj = SampleEntity.Sample.objects
    data_obj = sample_obj.create(**request_input)

    if type(data_obj) != "None":
        request_input["id"] = data_obj.id
        result = request_input

    return result


def update(id, request_input) -> object:
    result = None

    sample_obj = SampleEntity.Sample.objects
    data_obj = sample_obj.get(id=id)

    data_obj.name = request_input["name"]
    data_obj.mobile = request_input["mobile"]

    data_obj = data_obj.save(force_update=True)  # force_update 避免自动切换成插入数据

    if type(data_obj) != "None":
        request_input["id"] = id
        result = request_input

    return result


def delete(id, request_input) -> object:
    result = None

    sample_obj = SampleEntity.Sample.objects
    data_obj = sample_obj.get(id=id)

    # 硬删除
    # data_obj.delete(using=DEFAULT_DB_ALIAS, keep_parents=False)

    # 软删除
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data_obj.deleted_at = now_str
    data_obj = data_obj.save(force_update=True)

    if type(data_obj) != "None":
        result = dict()
        result["id"] = id

    return result


def read(match_query):
    obj = SampleEntity.Sample.objects
    query_set = obj.all()

    # 根据 ?_search=default 参数, 切换 捕捉到 ?type=1&status=1 ...的值的运算符.
    rule = {}
    action = match_query.search_action()
    # if action == "default":
    #     rule["id"] = "="
    #     rule["name"] = "like"

    # 捕捉 ?type = 1 & status = 1...的值, 转化成查询数组
    filter_tup = ()
    search_dict = match_query.search(rule, filter_tup)
    if len(search_dict) != 0:
        query_set = query_set.filter(**search_dict)

    # ?_sort = -id
    orders = match_query.sort()
    if len(orders) != 0:
        query_set = query_set.order_by(*orders)

    # 默认排除 软删除
    query_set = query_set.with_trashed()

    # 转换字典结构
    data = query_set.values()[0:1]

    # ?_extend = user, info - 副表扩展查询标记.
    extends = match_query.extend()
    if len(extends) != 0:
        if 'user' in extends:
            print("extends::", extends)

    # ?_include = user, info - 副表关联模型, 用于数据输出, 不是查询条件.
    includes = match_query.include()
    if len(includes) != 0:
        ind = 0
        for item in data:
            data[ind]['user'] = None
            data[ind]['users'] = None
            if 'user' in includes:
                user_id = item['id']
                user = query_set.user_set(user_id)
                data[ind]['user'] = model_to_dict(user, exclude='pass_word')
            if 'users' in includes:
                user_id = item['id']
                users = query_set.users_set(user_id)
                data[ind]['users'] = [item for item in users.values()]
            ind += 1
            break

    return data[0]


def index(match_query):
    obj = SampleEntity.Sample.objects
    query_set = obj.all()

    # 根据 ?_search=default 参数, 切换 捕捉到 ?type=1&status=1 ...的值的运算符.
    rule = {}
    action = match_query.search_action()
    # if action == "default":
    #     rule["id"] = "="
    #     rule["name"] = "like"

    # 捕捉 ?type = 1 & status = 1...的值, 转化成查询数组
    filter_tup = ()
    search_dict = match_query.search(rule, filter_tup)
    if len(search_dict) != 0:
        query_set = query_set.filter(**search_dict)

    # ?_sort = -id
    orders = match_query.sort()
    if len(orders) != 0:
        query_set = query_set.order_by(*orders)

    # 默认排序
    query_set = query_set.order_by("-updated_at")

    # 默认排除 软删除
    query_set = query_set.with_trashed()

    # ?_pagination = true
    metas = match_query.pagination()
    start_row = (metas['page'] - 1) * metas['page_size']
    end_row = metas['page'] * metas['page_size']
    # 合计
    counts = query_set.count()
    if counts > 0:
        metas['total'] = counts
        metas['total_page'] = int(counts / metas['page_size'])

    # 转换字典结构
    data = query_set.values()[slice(start_row, end_row)]

    # ?_extend = user, info - 副表扩展查询标记.
    extends = match_query.extend()
    if len(extends) != 0:
        if 'user' in extends:
            print("extends::", extends)

    # ?_include = user, info - 副表关联模型, 用于数据输出, 不是查询条件.
    includes = match_query.include()
    if len(includes) != 0:
        ind = 0
        for item in data:
            data[ind]['user'] = None
            data[ind]['users'] = None
            if 'user' in includes:
                user_id = item['id']
                user = query_set.user_set(user_id)
                data[ind]['user'] = model_to_dict(user, exclude='pass_word')
            if 'users' in includes:
                user_id = item['id']
                users = query_set.users_set(user_id)
                data[ind]['users'] = [item for item in users.values()]
            ind += 1

    return data, metas
