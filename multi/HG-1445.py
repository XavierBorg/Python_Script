#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/8/28
# @Author：xiajunbo
# 关自动恢复+接管SP2+ d-i-s-s下下电盘上电盘触发raid重建+ 重建时开自动恢复

import re, time
from main import conn as con, Vari as v, function as func
from pop import HA,Driver,disk

if __name__ == '__main__':

    disk_lisk = ['7:1:1:5','7:1:1:6']
    count = 0
    while True:
        count = count + 1
        print (count)
        ha.dis_autoRecover(v.q1_ip[1])
        ha.takeover(v.q1_ip[1],'SP2')
        time.sleep(120)
        ha.ha_check(v.q1_ip[1],v.d_i_s_s)
        # 触发重建
        con.connect_device(v.q1_ip[1])
        disk.remove(disk_lisk)
        time.sleep(600)
        disk.add(disk_lisk)
        time.sleep(60)
        # 启用ha恢复
        ha.en_autoRecover(v.q1_ip[1])
        time.sleep(600)
        ha.ha_check(v.q1_ip[1], v.s_s_s_s)
        print()
