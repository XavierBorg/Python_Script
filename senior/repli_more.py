#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2025/4/17
# @Author：xiajunbo

import re, time
from main import conn as con, Vari as v, function as func
from senior import repli


# 反复开始/暂停组复制
def start_pause_repli(local,remote,uuid):
    repli.start_group_Repli(local,remote,uuid)
    time.sleep(300)
    repli.pause_group_Repli(local,remote,uuid)
    time.sleep(300)

# 反复开始/暂停扫描
def start_pause_scan(local,remote,uuid):
    repli.startScan_Repli(local,remote,uuid)
    time.sleep(300)
    repli.stopScan_group_Repli(local,remote,uuid)
    time.sleep(300)


if __name__ == '__main__':
    con.connect_device(v.d1_ip[1])

    count = 0
    src = ""
    dev = ""

    while True:
        count = count + 1
        print(count)
        start_pause_repli(src,dev,v.d1_uuid)
        repli.swap_group_Repli(src,dev,v.d1_uuid)
        repli.modify_Repli_mode(src, dev,"sync" ,v.d1_uuid)
        time.sleep(1800)



'''
反复暂停开始复制：start_pause_repli(src,dev,v.d1_uuid)   
反复暂停开始扫描：start_pause_scan(src,dev,v.d1_uuid) 
反复反转：repli.swap_group_Repli(src,dev,v.d1_uuid) 
反复修改复制模式：repli.modify_Repli_mode(src, dev,"sync" ,v.d1_uuid) 
'''