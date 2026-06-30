#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/8/1
# @Author：xiajunbo

import time
from pop import HA
from main import Vari as v
from pop import disk


# 两种ha结合
def hwm_dead_disk():
    op_sp = ['SP2']
    count = 0
    while True:
        count = count + 1
        print (count)
        disk.diskRemove()
        ha.hwmDown(v.q1_ip[1], op_sp)
        ha.dead(v.q1_ip[4])
        time.sleep(1800)
        ha.ha_check(v.q1_ip[1], v.s_s_s_s)


# hwm交替下电
def hwm():
    op_sp = ['sp2', 'sp3', 'sp4']
    count = 0
    while True:
        count = count + 1
        print (count)
        ha.hwmDown_auto(v.q1_ip[1], op_sp, v.s_s_s_s, 1)


# 重启
def reboot():
    op_sp = ['SP1','SP3']
    count = 0
    while True:
        count = count + 1
        print (count)
        ha.reboot_auto(v.q1_ip[2], op_sp, v.s_s_s_s, 1)


# 死机
def dead():
    # 需要连接的ip
    op_sp = ['172.25.254.81']
    count = 0
    while True:
        count = count + 1
        print (count)
        ha.dead_auto(v.q3_ip[2], op_sp, v.s_s_s_s, 1)


# 四个sp轮流死机(恢复到s-s-s-s)
def dead_roll():
    # 需要连接的ip
    op_sp = ['172.25.241.61', '172.25.241.62', '172.25.241.63', '172.25.241.64']
    count = 0
    while True:
        count = count + 1
        print (count)
        ha.dead_auto(v.q1_ip[2], v.q1_ip[1], v.s_s_s_s, 1)
        ha.dead_auto(v.q1_ip[3], v.q1_ip[2], v.s_s_s_s, 1)
        ha.dead_auto(v.q1_ip[4], v.q1_ip[3], v.s_s_s_s, 1)
        ha.dead_auto(v.q1_ip[1], v.q1_ip[4], v.s_s_s_s, 1)


# 交替接管SP: SSSS状态下，HA自动恢复禁用。接管SP2端，10分钟后接管SP3端，20分钟后接管SP4端，半个小时后恢复SSSS，5分钟后继续下一轮测试；
def haTakeover():
    count = 0
    while True:
        count = count + 1
        print (count)
        ha.dis_autoRecover(v.q2_ip[1])
        ha.takeover(v.q2_ip[1], 'SP2')
        time.sleep(600)
        ha.takeover(v.q2_ip[1], 'SP3')
        time.sleep(1200)
        ha.takeover(v.q2_ip[1], 'SP4')
        time.sleep(1800)
        ha.en_autoRecover(v.q2_ip[1])
        ha.ha_check(v.q2_ip[1], v.s_s_s_s)
        time.sleep(300)


if __name__ == '__main__':
    reboot()