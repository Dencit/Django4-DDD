import re
#
from extend.convert.dict import DictFormat


class MatchQuery(object):
    query_dict = dict

    # 实例设置
    def __init__(self, request_query):
        self.query_dict = request_query

    # 单例
    def __call__(self, *args, **kwargs):
        return self

    # 检查查询参数存在
    def query_exist(self):
        # 合并 默认 排除字段
        out_query_tup = (
            "_pagination", "_page", "_page_size",
            "_where", "_where_in", "where_in_sort", "_include", "_extend", "_search",
            "_sort", "_group", "_time",
        )
        # 执行过滤
        query_dict = DictFormat().diff_key(self.query_dict, out_query_tup)
        return query_dict

    # 查询动作标记
    def search_action(self):
        action = "default"
        query_dict = self.query_dict
        if len(query_dict) != 0 and query_dict.get("_search"):
            action = self.query_dict["_search"]
            print("action::", action)  #
        return action

    # 截取关联查询标记
    def include(self):
        include_list = []
        query_dict = self.query_dict
        if len(query_dict) != 0 and query_dict.get("_include"):
            include_str = query_dict.get("_include")
            include_list = include_str.split(",")
            print("include_list::", include_list)  #
        return include_list

    # 截取扩展查询标记
    def extend(self):
        extend_list = []
        query_dict = self.query_dict
        if len(query_dict) != 0 and query_dict.get("_extend"):
            extend_str = query_dict.get("_extend")
            extend_list = extend_str.split(",")
            print("extend_list::", extend_list)  #
        return extend_list

    # 截取筛选参数
    def search(self, rule, filter_tup):
        # 返回结构
        search_dict = {}
        # 合并 默认 排除字段
        out_query_tup = (
            "_pagination", "_page", "_page_size",
            "_where", "_where_in", "where_in_sort", "_include", "_extend", "_search",
            "_sort", "_group", "_time",
        )
        # 合并 默认 和 自定义 排除字段
        merged_tuple = out_query_tup + filter_tup
        # 执行过滤
        query_dict = DictFormat().diff_key(self.query_dict, merged_tuple)
        # print("query_dict::", self.query_dict)  #
        if len(query_dict) != 0:
            for key, value in query_dict.items():
                operator = "="
                if DictFormat().is_set(rule, key):
                    operator = rule[key]
                # 筛选运算符预处理
                key, ope, value = self.search_operator(key, operator, value)
                # print("key, ope, value::", key, ope, value)  #
                #
                search_dict[key] = value
            print("search_dict::", search_dict)  #
        return search_dict

    # 筛选运算符预处理
    def search_operator(self, key, operator, value):
        # 暂存字段名
        key_tmp = key
        #
        if operator == "like":  # 模糊筛选处理
            key = key_tmp + "__icontains"
            match_l = re.compile(r"^(\%|\*).*").match(value)
            match_r = re.compile(r".*(\%|\*)$").match(value)
            # print("match_l::", match_l)  #
            # print("match_r::", match_r)  #
            if match_l:
                key = key_tmp + "__iendswith"
            if match_r:
                key = key_tmp + "__istartswith"
            if match_l and match_r:
                key = key_tmp + "__icontains"
            #
            value = re.compile(r"(\%|\*)").sub("", value)
        #
        if operator == "=":
            reg = re.compile(r"(,|\%|\*)")
            match = reg.findall(value)
            # print("match::", match)  #
            if len(match) != 0:
                if match[0] == ",":
                    key = key_tmp + "__in"
                    #
                    operator = "IN"
                    value = value.split(",")
                if match[0] == "%" or match[0] == "*":
                    match_l = re.compile(r"^(\%|\*).*").match(value)
                    match_r = re.compile(r".*(\%|\*)$").match(value)
                    # print("match_l::", match_l)  #
                    # print("match_r::", match_r)  #
                    if match_l:
                        key = key_tmp + "__iendswith"
                    if match_r:
                        key = key_tmp + "__istartswith"
                    if match_l and match_r:
                        key = key_tmp + "__icontains"
                    #
                    operator = "LIKE"
                    value = reg.sub("", value)
            else:
                key = key_tmp + "__exact"

        return key, operator, value

    # 排序-sort参数转换
    def sort(self):
        sort_list = []
        query_dict = self.query_dict
        if len(query_dict) != 0 and query_dict.get("_sort"):
            sort_str = query_dict["_sort"]
            sort_list = sort_str.split(",")
            print("sort_list::", sort_list)  #
        return sort_list

    # 翻页处理
    def pagination(self):
        query_dict = self.query_dict
        # 默认值
        pagination = False
        page = 1
        page_size = 20
        # 获取参数
        if query_dict.get("_pagination") is None or query_dict.get("_pagination") != "false":
            pagination = True
            if query_dict.get("_page"):
                page = int(query_dict.get("_page"))
            if query_dict.get("_page_size"):
                page_size = int(query_dict.get("_page_size"))
        # 限制范围
        if page < 1:
            page = 1
        if page_size > 100:
            page_size = 100
        offset = (page - 1) * page_size
        # meta结构
        meta_dict = dict(
            pagination=pagination,
            page=page,
            page_size=page_size,
            offset=offset,
            page_total=0,
            total=0
        )
        print("meta_dict::", meta_dict)  #
        return meta_dict
