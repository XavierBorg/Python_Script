#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/8/1
# @Author：xiajunbo

import re
from main import conn as con, Vari as v


# 判断参数类型：数字、字符串、数组
def paramType(param):
    types = (int, float, complex)
    if isinstance(param, types):
        return 'number'
    elif isinstance(param, str):
        return 'str'
    elif isinstance(param, list):
        return 'list'
    else:
        return


# 判断参数为组还是lun
def isGroup(*arg):
    """
    用于需要区分lun和 group对应下，对应不同的命令
    @param arg: arg[0]为判断值，支持输入字符串和列表 ；arg[1]为应用场景，一般情况可省略
    @return: 判断是lun or group；一般的，返回的是l和g; 对于复制，返回的是p和P
    """
    paramType1 = paramType(arg[0])
    if paramType1 == 'str':
        if len(arg) == 1:
            res = 'l' if re.search('CG-', arg[0]) is None else 'g'
        elif arg[1] == 'repli':
            res = 'p' if re.search('CG-', arg[0]) is None else 'P'
        return res
    elif paramType1 == 'list':
        resList = []
        for i in range(0, len(arg[0])):
            if len(arg) == 1:
                resList.append('l' if re.search('CG-', arg[0][i]) is None else 'g')
            elif arg[1] == 'repli':
                resList.append('p' if re.search('CG-', arg[0][i]) is None else 'P')
        return resList
    else:
        con.stopScript()


# 判断参数为组还是lun
def isGroup_repli(*arg):
    """
    用于需要区分lun和 group对应下，对应不同的命令
    @param arg: arg[0]为判断值，支持输入字符串和列表 ；arg[1]为应用场景，一般情况可省略
    @return: 判断是lun or group；一般的，返回的是l和g; 对于复制，返回的是p和P
    """
    paramType1 = paramType(arg[0])
    if paramType1 == 'str':
        if len(arg) == 1:
            res = 'l' if re.search('CG-', arg[0]) is None else 'L'
        elif arg[1] == 'repli':
            res = 'r' if re.search('CG-', arg[0]) is None else 'R'
        return res
    elif paramType1 == 'list':
        resList = []
        for i in range(0, len(arg[0])):
            if len(arg) == 1:
                resList.append('l' if re.search('CG-', arg[0][i]) is None else 'L')
            elif arg[1] == 'repli':
                resList.append('r' if re.search('CG-', arg[0][i]) is None else 'R')
        return resList
    else:
        con.stopScript()


# 判断参数的个数
def argNum(*args):
    if len(args) == 2:
        print((args[0] + args[1]))
    else:
        print((args[0]))


# 判断IP是双控还是四控
def devType(ip):
    con.connect_device(ip)
    cmd1 = 'echo  ha mgt getstatus  | /odsp/bin/odsp-cli'
    res = con.cmdReturn(cmd1)

    # 通过查找ha状态里面有几个控制器判断
    find = ['SP1', 'SP2', 'SP3', 'SP4']
    count = sum(res.count(sub) for sub in find)
    dev_type = 'Q' if count == 4 else 'D'
    return dev_type

# 用于远程高级功能对，返回 -u %s 用于命令拼接(例如远程复制)
def getUUID(dev_uuid):
    """获取-u参数，如果dev_uuid不为None则返回 ' -u xxx'，否则返回空字符串"""
    return ' -u %s' % dev_uuid if dev_uuid else ''

# 批量执行单个命令
def Muti_op():
    # A = []
    # B = []
    for i in range(1, 51):
        a = "Thin-LUN-" + str(i).zfill(4)
        b = 'Replica-Thin-LUN-' + str(i).zfill(4)
        # repli.start_Repli(a, b)


if __name__ == '__main__':
    con.connect_device(v.d1_ip)
    print()
