#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/9/11
# @Author：xiajunbo
# SP1 和 SP2 交替下电 重启 死机

import re, time
from main import conn as con, Vari as v, function as func
from pop import HA

if __name__ == '__main__':
    count = 0
    while True:
        count = count + 1
        print (count)
        op1 = 'sp1'
        op2 = 'sp2'
        Pop1 = 'SP1'
        Pop2 = 'SP2'
        # --Hwm下电
        ha.hwmDown(v.q2_ip[2], op1)
        time.sleep(600)
        ha.ha_check(v.q2_ip[2],v.s_s_s_s)

        ha.hwmDown(v.q2_ip[1], op2)
        time.sleep(600)
        ha.ha_check(v.q2_ip[1],v.s_s_s_s)

        # --交替重启
        ha.reboot(v.q2_ip[2], Pop1)
        time.sleep(600)
        ha.ha_check(v.q1_ip[2],v.s_s_s_s)

        ha.reboot(v.q2_ip[1], Pop2)
        time.sleep(600)
        ha.ha_check(v.q2_ip[1],v.s_s_s_s)

        # --交替死机
        ha.dead(v.q2_ip[1])
        time.sleep(900)
        ha.ha_check(v.q2_ip[2],v.s_s_s_s)

        ha.dead(v.q2_ip[2])
        time.sleep(900)
        ha.ha_check(v.q2_ip[1],v.s_s_s_s)

        print()
