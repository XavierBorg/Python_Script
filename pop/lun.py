#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re, time
from main import conn as con, Vari as v, function as func


# 创建共享lun-SLUA
def createShareSLUA(name):
    cmd1 = 'echo lun mgt createthinlun -n %s -p Pool-1 -s 100 -m share -u SLUA | /odsp/bin/odsp-cli ' %(name)
    print(con.cmdResult(cmd1) + "create share-lun slua:  %s  " % name + v.date(),end='')


# 创建共享LUN-ALUA
def createShareALUA(name,owner):
    # -s lun大小；-m 精简lun类型； -u 所属类型
    cmd1 = 'echo lun mgt createthinlun -n %s -p Pool-1 -s 100 -m share -u ALUA -o %s| /odsp/bin/odsp-cli ' % (name,owner)
    print(con.cmdResult(cmd1) + "create share-lun alua:  %s  " % name + v.date(),end='')


# 创建独立精简lun-SLUA
def createSingeSLUA(name):
    cmd1 = 'echo lun mgt createthinlun -n %s -p Pool-1 -s 100 -m single -u SLUA | /odsp/bin/odsp-cli ' %(name)
    print(con.cmdResult(cmd1) + "create  singel-lun slua:  %s  " % name + v.date(),end='')


# 创建独立精简lun-ALUA
def createSingeALUA(name,owner):
    cmd1 = 'echo lun mgt createthinlun -n %s -p Pool-1 -s 100 -m single -u ALUA -o %s | /odsp/bin/odsp-cli ' %(name,owner)
    print(con.cmdResult(cmd1) + "create singel-lun alua:  %s  " % name + v.date(),end='')


# 创建普通lun-SLUA
def createThickSLUA(name):
    # -s lun大小； -u 所属类型; -R raid
    cmd1 = 'echo  lun mgt createthicklun -n %s  -p Pool-1 -s 100 -R RAID-0001 -u SLUA| /odsp/bin/odsp-cli ' % (name)
    print(con.cmdResult(cmd1) + "create thick-lun slua:  %s  " % name + v.date(),end='')


# 创建普通lun-SLUA
def createThickALUA(name,owner):
    # -s lun大小； -u 所属类型; -R raid
    cmd1 = 'echo lun mgt createthicklun -n %s  -p Pool-1 -s 100 -R RAID-0001 -u ALUA -o %s| /odsp/bin/odsp-cli ' % (name,owner)
    print(con.cmdResult(cmd1) + "create thick-lun alua:  %s  " % name + v.date(),end='')


# 删除LUN
def delete_lun(lunName):
    cmd1 = 'echo  yes | /odsp/bin/odsp-cli -e "lun mgt delete  -n %s" ' % lunName
    print(con.cmdResult(cmd1) + "%s delete  lun " % lunName + v.date(),end='')


# 修改所属
def owner_Shift(lun,toOwner):
    cmd = 'echo lun mgt shift -n %s -o %s | /odsp/bin/odsp-cli' % (lun, toOwner)
    print(con.cmdResult(cmd) + "%s owner shift to %s" % (lun,toOwner) + v.date(),end='')


# 查询所属
def owner_query(lun):
    cmd = 'echo lun mgt query -n %s  | /odsp/bin/odsp-cli' % lun
    queryResult = con.cmdReturn(cmd)

    pattern = r"Current Owner\(SP\):(.+)"  # 需要匹配的内容
    match = re.search(pattern, queryResult)
    owner = match.group(1).strip()
    print("【Success】%s owner is  %s" % (lun, owner) + v.date(), end='')
    return owner


# 查询组成员名称
def GroupNember_query(local):
    cmd = 'echo lun group querylunlist -g %s | /odsp/bin/odsp-cli' % local
    queryResult = con.cmdReturn(cmd)

    # 使用正则表达式匹配所有LUN名称
    pattern = r"Name:\s*(.*?)\s*\n"
    lunNameList = re.findall(pattern, queryResult)

    # 过滤空结果并去除前后空格
    lunNameList = [name.strip() for name in lunNameList if name.strip()]

    print("【Success】%s lunlist " % (local) + v.date())
    return lunNameList


# lun扩容
def expand(lunName, expandSize):
    # 默认GB
    cmd = 'echo lun mgt expandthinlun -n %s -s %sGB  | /odsp/bin/odsp-cli' % (lunName, expandSize)
    print(con.cmdResult(cmd) + "%s expand %sGB  " % (lunName, expandSize) + v.date(),end='')


# DDSR创建
def ddsr_create(poolName):
    cmd1 = 'echo   datareduction ddsr  create -p %s | /odsp/bin/odsp-cli' % poolName  # 修改
    print(con.cmdResult(cmd1) + "%s ddsr create" % poolName + v.date())


# DDSR删除
def ddsr_delete(poolName):
    cmd1 = 'echo   datareduction ddsr  delete -p %s | /odsp/bin/odsp-cli' % poolName  # 修改
    print(con.cmdResult(cmd1) + "%s ddsr delete" % poolName + v.date(),end='')


# 组成员查询
def query_lunList(group):
    cmd1 = 'echo   lun group querylunlist -g %s | /odsp/bin/odsp-cli' % group  # 修改
    lun_list = re.findall(r'Name: (.+?)\n',con.cmdReturn(cmd1))
    return lun_list


# 创建组
def group_create(group_name):
    cmd1 = 'lun group create -g %s' % group_name
    print(con.cmdResult(cmd1) + "create group %s " % group_name + v.date(),end='')


# 加入组成员
def group_addMember(group_name, member):
    cmd1 = 'lun group addlun -g %s -l %s' % (group_name, member)
    print(con.cmdResult(cmd1) + "%s create single lun " % group_name + v.date(),end='')







