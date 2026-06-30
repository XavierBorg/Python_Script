#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/9/20
# @Author：xiajunbo

import re, time
from main import conn as con, Vari as v, function as func

from main import conn as con


# 搜关键词
def find_keyword(ip, keyWord, searchTime):
    print('============== Start find keyword:  [%s] in %s ================' % (keyWord, searchTime))
    for i in range(0, len(ip)):
        con.connect_device(ip[i])
        print("【%s】" % ip[i])
        for j in range(0, len(searchTime)):
            cmd1 = 'cat /var/log/messages    | grep "%s" | grep "%s" -aiF' % (keyWord, searchTime[j])
            cmd2 = 'zcat /var/log/messages.* | grep "%s" | grep "%s" -aiF' % (keyWord, searchTime[j])
            print(con.cmdReturn(cmd1), end=' ')
            print(con.cmdReturn(cmd2), end=' ')
        print()
        con.disconnect_device()


if __name__ == '__main__':
    time = ['Apr  7', 'Apr  8']
    keyList = ['call trace', 'failed', 'Failed to decompress data']
    devList_57 = ['172.34.66.89','172.34.66.90']
    devList_141 = ['172.25.242.141', '172.25.242.142']

    for key in keyList:
        find_keyword(devList_57, key, time)

'''
关键打印：
cache释放写缓存打印: 'Release cell num is' 
无效段表打印：'piecewice_distr has invalid segment'
超时打印 ‘’
'''
