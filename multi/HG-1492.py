#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/9/3
# @Author：xiajunbo
# hwm下电SP3，构造s-s-i-d状态，再死机SP4,
import re, time
from main import conn as con, Vari as v, function as func
from pop import HA

if __name__ == '__main__':
    count = 0
    op = 'sp3'
    while True:
        count = count + 1
        print(count)
        ha.dis_autoRecover(v.q1_ip[1])
        ha.hwmDown(v.q1_ip[1],op)
        ha.ha_check(v.q1_ip[1],v.s_s_i_d)
        time.sleep(5)
        ha.dead(v.q1_ip[4])
        ha.ha_check(v.q1_ip[1], v.d_d_i_i)
        ha.en_autoRecover(v.q1_ip[1])
        time.sleep(300)
        ha.ha_check(v.q1_ip[1], v.s_s_s_s)
        print()
