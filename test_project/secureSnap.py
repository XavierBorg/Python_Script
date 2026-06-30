#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/2/1
# @Author：xiajunbo
from main import conn as con, Vari as v, function as func


# 查询安全时钟
def clock_query():
    # cmd = 'echo snapshot clock query   | /odsp/bin/odsp-cli'
    cmd = 'cat /odsp/config/local/series_device.xml | grep "secure clock"'
    res = con.cmdReturn(cmd)
    # pattern1 = r"\b\d+\b"
    # pattern2 = r"\b\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\b"
    # match1 = re.search(pattern1, res)
    # match2 = re.search(pattern2, res)
    # # clock_second = match1.group()
    # clock = match2.group()
    print(res +v.date(), end=' ')


# 启用安全快照

# 修改安全快照
# 创建安全快照时间点
def modify_Secure(local,protection,autoDelete):
    paramType = con.paramType(local)
    # 字符串
    if paramType == 'str':
        cmd = 'echo snapshot mgt modifysecure -%s %s   -p %s -a %s | /odsp/bin/odsp-cli' % (con.isGroup(local), local,protection,autoDelete)
        print(con.cmdResult(cmd) + "%s modify secure  " % local + v.date(), end=' ')
    # 数组
    elif paramType == 'list':
        for i in range(0, len(local)):
            cmd = 'echo snapshot mgt modifysecure -%s %s   -p %s -a %s | /odsp/bin/odsp-cli' % (
            func.isGroup(local[i]), local[i], protection[i], autoDelete[i])
            print(con.cmdResult(cmd) + "%s modify secure  " % local[i] + v.date(), end=' ')
    else:
        con.stopScript()


# 创建安全快照时间点
def create_SecurePoint(local,protection,autoDelete):
    paramType = func.paramType(local)
    # 字符串
    if paramType == 'str':
        cmd = 'echo snapshot point createsecure -%s %s  -p %s -a %s  | /odsp/bin/odsp-cli' % (func.isGroup(local), local,protection,autoDelete)
        print(con.cmdResult(cmd) + "%s create_securePoint  " % local + v.date(), end=' ')
    # 数组
    elif paramType == 'list':
        for i in range(0, len(local)):
            cmd = 'echo snapshot point create -%s %s  | /odsp/bin/odsp-cli' % (func.isGroup(local[i]), local[i])
            print(con.cmdResult(cmd) + "%s create_point  " % local[i] + v.date(), end=' ')
    else:
        con.stopScript()

# 修改安全快照时间点

# 查询时间点信息
