#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/7/21
# @Author：xiajunbo

import re,time
from main import conn as con, Vari as v, function as func
from pop import HA, lun
from senior import repli


# 反复切所属
def shiftOwner():
    Lun_list = ['Thin-LUN-0001', 'Replica-Thin-LUN-0001','Replica-Thin-LUN-0001-1','Thin-LUN-0002','Replica-Thin-LUN-0002','Replica-Thin-LUN-0002-1', 'Thin-LUN-0003','Replica-Thin-LUN-0003','Replica-Thin-LUN-0003-1', 'Thin-LUN-0004', 'Replica-Thin-LUN-0004','Replica-Thin-LUN-0004-1','Thin-LUN-0005','Replica-Thin-LUN-0005', 'Replica-Thin-LUN-0005-1','Thin-LUN-0006','Replica-Thin-LUN-0006','Replica-Thin-LUN-0006-1',
                'Thin-LUN-0007', 'Replica-Thin-LUN-0007','Replica-Thin-LUN-0007-1','Thin-LUN-0008', 'Replica-Thin-LUN-0008','Replica-Thin-LUN-0008-1','Thin-LUN-0009', 'Replica-Thin-LUN-0009','Replica-Thin-LUN-0009-1','Thin-LUN-0010','Replica-Thin-LUN-0010','Replica-Thin-LUN-0010-1']
    con.connect_device(v.q1_ip[1])
    while True:
        status1 = repli.cheak_Status('CG-T', 'CG-repli-T','Idle')
        status2 = repli.cheak_Status('CG-T', 'CG-repli-T2','New')
        if status1 == 'equal' and status2 == 'equal':
            break
        else:
            time.sleep(300)
    split('CG-T', 'CG-repli-T')
    resume('CG-T', 'CG-repli-T2', 'forward')
    time.sleep(300)
    lun.owner_Shift(Lun_list)
    time.sleep(600)

    while True:
        status1 = repli.cheak_Status('CG-T', 'CG-repli-T','New')
        status2 = repli.cheak_Status('CG-T', 'CG-repli-T2','Idle')
        if status1 == 'equal' and status2 == 'equal':
            break
        else:
            time.sleep(300)
    resume('CG-T', 'CG-repli-T', 'forward')
    split('CG-T', 'CG-repli-T2')
    time.sleep(300)
    lun.owner_Shift(Lun_list)
    time.sleep(600)


# 反复分离/恢复
def spit_resume():
    con.connect_device(v.q1_ip[1])
    split('CG-T', 'CG-repli-T')
    time.sleep(900)
    resume('CG-T', 'CG-repli-T', 'forward')
    time.sleep(900)

    '''
    # 1、分离状态，重启主SP1，下电从SP1,正向恢复
    con.connect_device(v.q1_ip[4])
    split('CG-T', 'CG-repli-T')
    time.sleep(60)
    op = ['SP1']
    ha.reboot_auto(v.q1_ip[4],op,v.s_s_s_s,1)
    ha.hwmDown_auto(v.q2_ip[4], op, v.s_s_s_s, 1)
    con.connect_device(v.q1_ip[4])
    resume('CG-T', 'CG-repli-T', 'forward')
    time.sleep(600)

    repli.modify_mode('CG-T', 'CG-repli-T', 'async')
    con.connect_device(v.q1_ip[4])
    split('CG-T', 'CG-repli-T')
    time.sleep(60)
    op = ['SP1']
    ha.reboot_auto(v.q1_ip[4], op, v.s_s_s_s, 1)
    ha.hwmDown_auto(v.q2_ip[4], op, v.s_s_s_s, 1)
    con.connect_device(v.q1_ip[4])
    resume('CG-T', 'CG-repli-T', 'forward')
    time.sleep(600)

    repli.modify_mode('CG-T', 'CG-repli-T', 'sync')
    time.sleep(1200)
    # repli.query_repliStatus('CG-0002', 'CG-0002')
'''


# 分离5min后重启（防止回滚）+ s-s后恢复复制+ 2min后重启 + 恢复s-s 10min
def all_op():
    # repli.start_Repli('CG-A-1', 'CG-B-3')
    # time.sleep(600)

    op1 = ['SP1']
    op2 = ['SP2']
    con.connect_device(v.q1_ip[4])
    split('CG-A-1', 'CG-B-2')
    split('CG-A-1', 'CG-B-3')
    time.sleep(180)
    ha.reboot(v.q1_ip[4], op1)
    ha.reboot(v.q2_ip[4], op2)
    time.sleep(600)
    ha.ha_check(v.q1_ip[4], v.s_s_s_s)
    ha.ha_check(v.q2_ip[4], v.s_s_s_s)

    con.connect_device(v.q1_ip[4])
    resume('CG-A-1', 'CG-B-2', 'forward')
    resume('CG-A-1', 'CG-B-3', 'forward')
    time.sleep(180)
    ha.reboot(v.q1_ip[4], op1)
    ha.reboot(v.q2_ip[4], op2)
    time.sleep(300)
    ha.ha_check(v.q1_ip[4], v.s_s_s_s)
    ha.ha_check(v.q2_ip[4], v.s_s_s_s)

    time.sleep(600)


# 分离
def split(local, remote):
    paramType = func.paramType(local)
    # 字符串
    # 暂时只写了组的情况
    if paramType == 'str':
        cmd = 'echo replication mgt split -g %s -R %s | /odsp/bin/odsp-cli' % (
            local, remote)
        print(con.cmdResult(cmd) + "repli split %s to %s " % (local, remote) + v.date(), end=' ')
    else:
        con.stopScript()


# 恢复
def resume(local, remote, type):
    paramType = func.paramType(local)
    # 字符串
    # 暂时只写了组的情况
    if paramType == 'str':
        cmd = 'echo replication mgt resume -g %s -R %s -d %s  | /odsp/bin/odsp-cli' % (
            local, remote, type)
        print(con.cmdResult(cmd) + " repli resume %s to %s  " % (local, remote) + v.date(), end=' ')
    else:
        con.stopScript()


# 查询分离/恢复状态
def query_split_status(local, remote):
    res1 = repli.query(local, remote)
    pattern = r"Pair Status: (.*?)\nNext Replication Time:"  # 需要匹配的内容
    match = re.search(pattern, res1)
    split_status = match.group(1)
    print("%s replit split Status is:  " % local + split_status + v.date())
    return split_status


# Src Split /Recover
if __name__ == '__main__':
    print()
