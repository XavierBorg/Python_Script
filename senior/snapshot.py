#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/4/15
# @Author：xiajunbo

import sys, re, time
from main import conn as con, Vari as v, function as func


# 创建时间点
def create_point(local):
    cmd = 'echo snapshot point create -%s %s  | /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s create_point  " % local + v.date(), end=' ')


# 删除时间点
def delete_point(local, point):
    cmd = 'echo snapshot point delete -%s %s -i %s  | /odsp/bin/odsp-cli' % (func.isGroup(local), local, point)
    print(con.cmdResult(cmd) + "%s delete_point  " % local + v.date(), end=' ')


# cow回滚
def cow_rollback(*args):
    # 字典（回滚对象，是否是时间点）
    cmd_dict = {
        ('l', 'no'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -l %s -V %s -f " ',# 源lun回滚到视图
        ('l', 'yes'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -l %s -i %s -f " ',# 源lun回滚到时间点
        ('v', 'no'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -v %s -i %s -f " ',# 视图回滚到时间点
    }

    isPoint = 'no'
    for arg in args:
        isPoint = 'yes' if func.paramType(arg) == 'number' else 'no'  # 这里实际只要判断到最后一个是不是数字就可以了
    cmd = cmd_dict[isView(args[0]), isPoint] % args

    # 这里需要补充组回滚中的情况
    not_Roll = 'There is no rollback task'
    while True:
        roll_status = roll_query(args[0])
        if re.search(not_Roll, roll_status) is not None:
            print(con.cmdResult(cmd) + "%s start rollback to %s " % (args[0], args[1]) + v.date(), end=' ')
            break
        elif re.search('Rollbacking', roll_status) is not None:
            print('【Success】' + "rollBacking ")
            time.sleep(60)
        else:
            print('rollback failed')
            exit(sys.exit())


# 查询回滚状态
def roll_query(local):
    # o回滚到t ,默认是查回滚对象
    cmd = 'echo yes  | /odsp/bin/odsp-cli -e "snapshot rollback query -%s %s -t o" ' % (func.isGroup(local), local)
    return con.cmdReturn(cmd)


# 启用COW
def cow_enable(local):
    cmd = 'echo snapshot mgt enable -t COW  -%s %s -m 8   | /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s cow_enable  " % local + v.date(), end=' ')


# 禁用COW
def cow_disable(local):
    cmd = 'echo snapshot mgt disable -%s %s   | /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s cow_disable  " % local + v.date(), end=' ')


# 初始化快照资源
def init_resource(local):
    cmd1 = 'echo snapshot resource initialize -l  %s  | /odsp/bin/odsp-cli' % local
    print(con.cmdResult(cmd1) + "%s resource initialize  " % local + v.date(), end=' ')


# 创建快照资源
def create_resource(local, raid):
    cmd1 = 'echo snapshot resource create -l %s -s 100GB -r %s | /odsp/bin/odsp-cli' % (local, raid)
    print(con.cmdResult(cmd1) + "%s resource create  " % local + v.date(), end=' ')


# 删除快照资源
def delete_resource(local):
    cmd1 = 'echo snapshot resource delete -l %s   | /odsp/bin/odsp-cli' % local
    print(con.cmdResult(cmd1) + "%s resource delete  " % local + v.date(), end=' ')


# 修改快照策略
def modify_snapStrategy(lun, snapshot_date, interval):
    # date = '\\"2015-07-10 17:20:00\“' ; -i 1h
    cmd1 = 'echo snapshot strategy modify -l %s -s %s -i %s| /odsp/bin/odsp-cli' % (lun, snapshot_date, interval)
    print(con.cmdResult(cmd1) + "%s snapshot strategy modify: %s,%s " % (lun,snapshot_date,interval) + v.date(), end=' ')


# 是否是视图
def isView(arg):
    if re.search('View-', arg) is None:
        res = 'l'
    else:
        res = 'v'
    return res

#