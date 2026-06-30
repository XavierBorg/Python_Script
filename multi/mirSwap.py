#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/9/26
# @Author：xiajunbo
# 基本反转用例：手动| 禁用cache| 重启

import re, time
from main import conn as con, Vari as v, function as func
from senior import dualActive
from pop import HA,cache


# 手动反转
def mirror_swap():
    cmd = 'echo mirror mgt swap -n | /odsp/bin/odsp-cli'
    print(con.cmdResult(cmd) + "%s mirror swap " + v.date(), end=' ')


# 禁用cache反转
def cacheSwap():
    count = 1
    while True:
        print(count)
        count = count + 1
        # lun均在已同步情况下进行
        dualActive.querySyn()
        cache.cache_Shift()
        # 30min一次
        time.sleep(1800)
        print()


# 主重启反转
def rebootSwap():
    count = 1
    op = ['SP2', 'SP1']
    while True:
        print(count)
        count = count + 1
        con.connect_device(v.double_ip[3])
        dualActive.querySyn()
        ha.reboot(v.double_ip[3], op)
        time.sleep(900)
        print()


if __name__ == '__main__':
    print()
