#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/9/23
# @Author：xiajunbo
# 反复开始复制+查询组复制
import time

from main import conn as con, Vari as v
from multi import  haAuto as m
from pop import lun
from senior import repli

if __name__ == '__main__':
    con.connect_device(v.q2_ip[1])
    count = 0
    while True:
        count = count + 1
        print (count)
        repli.pauseRepliGrp('CG-0001', 'CG-sp1')
        time.sleep(300)
        repli.startRepliGrp('CG-0001', 'CG-sp1')
        repli.query1('Thin-LUN-0001', 'Thin-LUN-0129')
        repli.query('CG-0001', 'CG-sp1')
        time.sleep(300)
