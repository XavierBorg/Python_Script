#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo
import re, time
from main import conn as con, Vari as v, function as func


# 连接双控ITL
def con_ITl_V2(lun):
    for i in range(1, 3):
        cmd1 = 'echo  client itl maplun -i %s -t %s -l  %s  | /odsp/bin/odsp-cli' % (
            v.double_init, v.double_target[i], lun)
        con.cmdResult(cmd1)
    print("【success】%s  connect itl " % lun + v.date(), end=' ')


# 连接四控ITL
def con_ITl_V4(lun):
    for i in range(1, 5):
        cmd1 = 'echo  client itl maplun -i %s -t %s -l  %s  | /odsp/bin/odsp-cli' % (v.quadra_init, v.quadra_target[i], lun)
        con.cmdResult(cmd1)
    print("【success】%s  connect itl " % lun + v.date(), end=' ')


# 取消ITL-双控
def discon_ITl_V2(lunName):
    for i in range(1, 3):
        cmd1 = 'echo  yes | /odsp/bin/odsp-cli -e "client itl forceunmaplun   -i %s -t %s -l  %s -f" ' % (
            v.double_init, v.double_target[i], lunName)
        con.cmdResult(cmd1)


# 取消ITL-四控
def discon_ITl_V4(lunName):
    for i in range(1, 5):
        cmd1 = 'echo  yes | /odsp/bin/odsp-cli -e "client itl forceunmaplun   -i %s -t %s -l  %s -f" ' % (v.quadra_init, v.quadra_target[i], lunName)
        con.cmdResult(cmd1)
    print("%s disconnect itl " % lunName)


if __name__ == '__main__':
    print()