#!/usr/bin/python3
# -*- coding: utf-8 -*-

import sys, re, time
import webbrowser

from main import conn as con, Vari as v, function as func
from pop import lun
from senior import snapshot as snap
from test_project import rowSnap
from pop import HA_more as haM
from pop import HA as ha


# 重建到父对象|时间点|CDP副本|ROW快照
def rebuild_all():
    count = 1
    con.connect_device(v.q1_ip[1])
    while True:
        print(count)
        count = count + 1
        rowSnap.rebuild('CG-0001-R1-250905190633')
        time.sleep(600)

        rowSnap.rebuild('CG-0001-R1-250905190633', 1125)
        time.sleep(600)


        #
        # rowSnap.rebuild('CG-0001-R1-250104223007', "CG-0001-R1-250103231355")
        # time.sleep(600)


# 取消激活/激活到父对象|时间点|CDP副本|ROW快照
def active_all():
    count = 1
    con.connect_device(v.q1_ip[1])
    while True:
        print(count)
        count = count + 1
        rowSnap.deActive("CG-0002-R1-251124190916")
        time.sleep(1800)
        rowSnap.active('CG-0002-R1-251124190916')
        time.sleep(1800)

# 反复回滚
def rollback():
    count = 1
    op2 = ['SP2']
    op3 = ['SP3']
    con.connect_device(v.q1_ip[1])
    while True:
        print(count)
        count = count + 1

        rowSnap.rollback('CG-0001-R1-250905190633', 'CG-0001-R1-250910185957')
        time.sleep(600)

        rowSnap.rebuild('CG-0001-R1-250910185957')
        time.sleep(600)

        rowSnap.rollback('CG-0001-R1-250910185957', 'CG-0001-R1-250905190633')
        time.sleep(600)


# 自动创建/删除ROW快照
def create_delete_ROW():
    count = 1
    con.connect_device(v.q1_ip[1])
    while True:
        print(count)
        snap1 = "CG-00001-t1-" + str(count)
        rowSnap.create_row("CG-0001",snap1)
        time.sleep(600)
        rowSnap.delete_row(snap1)
        time.sleep(60)
        count = count + 1


# cow回滚到视图/时间点 + 重启
def cowRoll_reboot():
    count = 1
    op1 = ['SP1']
    op2 = ['SP2']
    ip1 = '172.25.253.57'
    ip2 = '172.25.253.58'
    srcLun = ['LUN-0001', 'LUN-0002', 'Thin-LUN-0001', 'Thin-LUN-0002', 'Thin-LUN-0003', 'Thin-LUN-0004']
    view = ['View-LUN-0001-20240104103623-1', 'View-LUN-0002-20240104103623-1', 'View-Thin-LUN-0001-20240104103623-1',
            'View-Thin-LUN-0002-20240104103623-1', 'View-Thin-LUN-0003-20240104103623-1',
            'View-Thin-LUN-0004-20240104103623-1']
    con.connect_device(ip1)
    while True:
        print(count)
        count = count + 1

        # 回滚到时间点+重启 PS：时间点得建视图，否则自动创建时间点后可能会把时间点删除
        for i in range(0, len(srcLun)):
            snap.cow_rollback(srcLun[i], 7)
        time.sleep(3)
        haM.reboot_auto(ip1, op2, v.s_s, 2)

        # 回滚到视图+重启
        for i in range(0, len(srcLun)):
            snap.cow_rollback(srcLun[i], view[i])
        time.sleep(3)
        haM.reboot_auto(ip2, op1, v.s_s, 2)


# 激活+HA
def active_HA():
    count = 1
    op1 = ['SP1']
    while True:
        print(count)
        count = count + 1
        con.connect_device(v.d2_ip[2])
        rowSnap.rebuild('CG-0001-R1-250427151240')
        time.sleep(30)
        rowSnap.deActive('CG-0001-R1-250427151240')
        rowSnap.active('CG-0001-R1-250427151240',15)
        haM.takeover_more(v.d2_ip[2], op1, v.s_s,1)
        time.sleep(120)


# 回滚+重启
def rollback_reboot():
    count = 1
    op2 = ['SP2']
    op3 = ['SP3']
    con.connect_device(v.q1_ip[1])
    while True:
        print(count)
        count = count + 1

        # rollback('CG-R1', 'CG-R2')
        haM.reboot_auto(v.q1_ip[1], op2, v.s_s_s_s, 2)

        # rollback('CG-P1', 'CG-R2')
        haM.reboot_auto(v.q1_ip[1], op3, v.s_s_s_s, 2)


# 启禁用组cdp+重启
def enCdp_reboot():
    count = 1
    op1 = ['SP1']
    op2 = ['SP2']
    con.connect_device(v.q1_ip[1])
    CG1 = 'CG-0001'
    while True:
        print(count)
        count = count + 1

        lunL = lun.query_lunList(CG1)
        # 启用/禁用组cdp,需要先启用/禁用成员cdp，再对组操作
        for i in range(0, len(lunL)):
            rowSnap.enable_cdp(lunL[i])
        rowSnap.enable_cdp(CG1)
        haM.reboot_auto(v.q1_ip[1], op2, v.s_s, 2)
        ha.ha_check(v.q1_ip[1], v.s_s)

        # 创建组时间点
        for i in range(0, 8):
            snap.create_point(CG1)

        # 禁用组cdp
        for i in range(0, len(lunL)):
            rowSnap.disable_cdp(lunL[i])
        rowSnap.disable_cdp(CG1)
        haM.reboot_auto(v.q1_ip[1], op1, v.s_s, 2)
        ha.ha_check(v.q1_ip[1], v.s_s)


# 启禁用组cdp+ 死机
def enCdp_dead():
    count = 1
    while True:
        print(count)
        count = count + 1
        con.connect_device(v.q1_ip[1])
        # 启用/禁用组cdp 需要先启用/禁用成员cdp，再对组操作
        rowSnap.enable_cdp('Thin-LUN-0001-R1-231127174159')
        rowSnap.enable_cdp('Thin-LUN-0002-R1-231127174159')
        rowSnap.enable_cdp('Thin-LUN-0003-R1-231127174159')
        rowSnap.enable_cdp('Thin-LUN-0004-R1-231127174159')
        rowSnap.enable_cdp('CG-R1')
        ha.dead(v.q1_ip[3], v.q1_ip[1])

        con.connect_device(v.q1_ip[1])
        for i in range(0, 3):
            snap.create_point('CG-R1')
        rowSnap.disable_cdp('CG-R1')
        rowSnap.disable_cdp('Thin-LUN-0001-R1-231127174159')
        rowSnap.disable_cdp('Thin-LUN-0002-R1-231127174159')
        rowSnap.disable_cdp('Thin-LUN-0003-R1-231127174159')
        rowSnap.disable_cdp('Thin-LUN-0004-R1-231127174159')
        ha.dead(v.q1_ip[4], v.quadra_ip[1])


# 启禁用组cow+重启
def enCow_reboot():
    count = 1
    op1 = ['SP1']
    op2 = ['SP2']
    srcLun = ['LUN-0001', 'LUN-0002', 'Thin-LUN-0001', 'Thin-LUN-0002', 'Thin-LUN-0003', 'Thin-LUN-0004']
    raidList = ['RAID-0001', 'RAID-0001', 'RAID-0001', 'RAID-0001', 'RAID-0002', 'RAID-0002']
    con.connect_device(v.q1_ip[1])
    while True:
        print(count)
        count = count + 1
        # 启用/禁用组cow 需要先启用/禁用成员cow，再对组操作
        snap.create_resource(srcLun, raidList)
        for i in range(0, len(srcLun)):
            snap.cow_enable(srcLun[i])
        snap.cow_enable('CG-0001')
        haM.reboot_auto(v.q1_ip[1], op2, v.s_s, 2)

        for i in range(0, 8):
            snap.create_point('CG-0001')
        snap.cow_disable('CG-0001')
        for i in range(0, len(srcLun)):
            snap.cow_disable(srcLun[i])
        snap.delete_resource(srcLun)
        haM.reboot_auto(v.q1_ip[2], op1, v.s_s, 2)


# 创建cdp副本 + HWM下电SP2端
def crCdp_hwm():
    count = 1
    op1 = ['SP1']
    op2 = ['SP2']
    group = 'CG-R1'
    while True:
        print(count)
        count = count + 1
        con.connect_device(v.q1_ip[1])
        snap.create_point(group)
        point = count - 1
        rowSnap.create_cdpCopy(group, group + '-' + str(point), point)
        haM.hwmDown_auto(v.q1_ip[1], op2, v.s_s, 2)

        rowSnap.delete_row(group + '-' + str(point))
        haM.hwmDown_auto(v.q1_ip[1], op2, v.s_s, 2)


if __name__ == '__main__':
    # rollback()
    # active_HA()
    create_delete_ROW()

    # rebuild_all()

    # active_all()
    # active_all()
    # createROW()
    # createROW()