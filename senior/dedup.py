#!/usr/bin/python3
# -*- coding: utf-8 -*-
from main import conn as con, Vari as v


# 修改重删类型
def dedupType_modify(poolName,dedupMode):
    cmd1 = 'echo  datareduction pool modifydedupmode -d online -p %s | /odsp/bin/odsp-cli' % (poolName,dedupMode)  # 修改
    print(con.cmdResult(cmd1) + "%s modify dedupmode to %s" % (poolName, dedupMode) + v.date())


# 启用重删
def enable_Dedup(lunName):
    cmd1 = 'echo datareduction lun enablededup  -l %s  | /odsp/bin/odsp-cli' % (lunName)  # 修改
    print(con.cmdResult(cmd1) + "%s enable dedup" % (lunName) + v.date())


# 禁用重删
def disable_Dedup(lunName):
    cmd1 = 'echo datareduction lun disablededup  -l %s  | /odsp/bin/odsp-cli' % (lunName)  # 修改
    print(con.cmdResult(cmd1) + "%s disable dedup" % (lunName) + v.date())


# 启用压缩
def enable_Compress(lunName):
    cmd1 = 'echo datareduction lun  enablecompress  -l %s  | /odsp/bin/odsp-cli' % (lunName)  # 修改
    print(con.cmdResult(cmd1) + "%s enable Compress" % (lunName) + v.date())


# 禁用压缩
def disable_Compress(lunName):
    cmd1 = 'echo datareduction lun  disablecompress  -l %s  | /odsp/bin/odsp-cli' % (lunName)  # 修改
    print(con.cmdResult(cmd1) + "%s disable Compress" % (lunName) + v.date())


# 触发回收
def recyle(poolName):
    cmd1 = 'echo  datareduction pool scan -p %s | /odsp/bin/odsp-cli' % (poolName)  # 修改
    print(con.cmdResult(cmd1) + "%s recyle dedup" % (poolName) + v.date())


























#*****反复禁用启用重删**********
    # for i in range(1, 10):
    #     dedup.disable_Dedup('' + v.lunFlag + '%s' % (i))
    # time.sleep(120)
    # for i in range(1, 10):
    #     dedup.enable_Dedup('' + v.lunFlag + '%s' % (i))
    # time.sleep(120)
    # for i in range(1, 10):
    #     dedup.enable_Compress('' + v.lunFlag + '%s' % (i))
    # time.sleep(120)
    # for i in range(1, 10):
    #     dedup.disable_Compress('' + v.lunFlag + '%s' % (i))

# ************反复回收******************
   # for i in range(1, 2):
   #    dedup.recyle(v.poolList[i])
   # time.sleep(3600)