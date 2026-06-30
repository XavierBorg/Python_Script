#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re, time
from main import conn as con, Vari as v, function as func
from pop import lun


# 批量创建lun
def create():
    con.connect_device(v.q2_ip[1])
    # for i in range(1, 11):  # 修改起始id和和结尾id; 修改lun的名字前缀
    #     name = 'xjb-thin-' + str(i).zfill(4)
    #     owner = v.ownerV4[(i - 1) % len(v.ownerV4)]
    #     lun.createSingeALUA(name, owner)
    for i in range(11, 21):
        name = 'xjb-thin-' + str(i).zfill(4)
        lun.createSingeSLUA(name)


# 批量扩容lun
def expand():
    con.connect_device(v.q1_ip[1])
    for i in range(2, 21): # 修改起始id和和结尾id; 修改lun的名字前缀
        name = 'Clone-Thin-LUN-' + str(i).zfill(4)
        name1 = 'Clone-Thin-LUN-' + str(i).zfill(4) + "-R1-241120191623"
        name2 = 'Thin-LUN-' + str(i).zfill(4)
        name3 = "Thin-LUN-" + str(i).zfill(4) + "-R1-241120191623"

        lun.expand(name,100)
        lun.expand(name1, 100)
        # lun.expand(name2, 100)
        # lun.expand(name3, 100)


# 修改默认所属
def owner_Shift():
    con.connect_device(v.d1_ip[1])
    for i in range(1, 21):  # 修改起始id和和结尾id; 修改lun的名字前缀
        name = 'Thin-LUN-' + str(i).zfill(4)
        owner = lun.owner_query(name)
        if owner == 'SP1':
            targetOwner = 'SP2'
        elif owner == 'SP2':
            targetOwner = 'SP1'
        elif owner == 'SP3':
            targetOwner = 'SP4'
        else:
            targetOwner = 'SP3'
        lun.owner_Shift(name,targetOwner)
        time.sleep(5)


if __name__ == '__main__':
    count = 1
    while True:
        print(count)
        count = count + 1
        owner_Shift()
        time.sleep(1800)
    # expand()
