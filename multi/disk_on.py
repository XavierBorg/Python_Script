#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/10/23
# @Author：xiajunbo

import re, time
from main import conn as con, Vari as v, function as func
from pop import disk

if __name__ == '__main__':
    count = 0
    disklist = ['100:0:1:7']
    con.connect_device(v.q1_ip[1])
    while True:
        count = count + 1
        print(count)
        disk.remove(disklist)
        # disk.remove(disklist1)
        time.sleep(180)
        # disk.add(disklist)
        disk.add(disklist)
        time.sleep(180)

