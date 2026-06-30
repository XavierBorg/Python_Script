#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2025/1/17
# @Author：xiajunbo

import re, time
from main import conn as con, Vari as v, function as func
from pop import cache


# 批量修改读缓存策略
def modify_readCache():
    count = 1
    con.connect_device(v.q2_ip[1])
    while True:
        print(count)
        count = count + 1
        for i in range(1, 11):  # 修改起始id和和结尾id; 修改lun的名字前缀
            lun1 = 'Share-' + str(i).zfill(4)
            lun2 = 'LUN-' + str(i).zfill(4)
            cache.modify_rcache_allocMode(lun1,"dynamic")
            cache.modify_rcache_allocMode(lun2, "dynamic")
        time.sleep(600)
        for i in range(1, 11):  # 修改起始id和和结尾id; 修改lun的名字前缀
            lun1 = 'Share-' + str(i).zfill(4)
            lun2 = 'LUN-' + str(i).zfill(4)
            cache.modify_rcache_allocMode(lun1,"fixed",5)
            cache.modify_rcache_allocMode(lun2, "fixed", 5)
        time.sleep(600)


# 批量修改写缓存策略
def modify_writeCache():
    count = 1
    con.connect_device(v.q2_ip[1])
    while True:
        print(count)
        count = count + 1
        for i in range(1, 11):  # 修改起始id和和结尾id; 修改lun的名字前缀
            lun1 = 'Share-' + str(i).zfill(4)
            lun2 = 'LUN-' + str(i).zfill(4)
            cache.modify_wcache_allocMode(lun1,"dynamic")
            cache.modify_wcache_allocMode(lun2, "dynamic")
        time.sleep(1200)
        for i in range(1, 11):  # 修改起始id和和结尾id; 修改lun的名字前缀
            lun1 = 'Share-' + str(i).zfill(4)
            lun2 = 'LUN-' + str(i).zfill(4)
            cache.modify_wcache_allocMode(lun1,"fixed",5)
            cache.modify_wcache_allocMode(lun2, "fixed", 5)
        time.sleep(1200)


if __name__ == '__main__':
    # modify_readCache()
    modify_writeCache()