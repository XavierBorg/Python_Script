#!/usr/bin/python3
# -*- coding: utf-8 -*-

import sys, re, time
from main import conn as con, Vari as v, function as func
from pop import HA
from pop import lun
from senior import snapshot as snap


# 创建ROW快照
def create_row(local, remote):
    # 自动新建，并自己指定新的名字
    cmd = 'date;echo snapshot row create -%s %s -n %s  | /odsp/bin/odsp-cli;date' % (func.isGroup(local), local, remote)
    print(con.cmdResult(cmd) + "%s create_row to %s " % (local, remote) + v.date(),end='')


# 创建ROW副本
def create_rowCopy(local, remote):
    cmd = 'echo snapshot row createcopy -%s %s -n %s  | /odsp/bin/odsp-cli' % (func.isGroup(local), local, remote)
    print(con.cmdResult(cmd) + "%s create_rowCopy to %s  " % (local, remote) + v.date(),end='')


# 删除快照
def delete_row(local):
    cmd = 'echo snapshot row delete -%s %s -a delete| /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s delete_row  " % local + v.date(),end='')



# 启用CDP
def enable_cdp(local):
    cmd = 'echo snapshot mgt enable -t CDP  -%s %s -m 8   | /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s enable_cdp  " % local + v.date(),end='')


# 禁用CDP
def disable_cdp(local):
    cmd = 'echo snapshot mgt disable -%s %s   | /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s disable_cdp  " % local + v.date(),end='')


# 创建CDP副本
def create_cdpCopy(local, remote, point):
    cmd = 'echo snapshot row createcopy -%s %s -n %s  -i %s  | /odsp/bin/odsp-cli' % (func.isGroup(local), local, remote, point)
    print(con.cmdResult(cmd) + "%s create cdpCopy  to %s" % (local, remote) + v.date(),end='')


# 重建
def rebuild(*args):
    # 字典(源端判断是lun或group，输入参数个数判断是否是重建到父对象，最后一个参数判断是否是重建到时间点 ) 激活同理
    cmd_dict = {
        ('l', 1, 'no'): 'echo snapshot row rebuild -l %s  | /odsp/bin/odsp-cli',  # lun重建到父对象
        ('l', 2, 'no'): 'echo snapshot row rebuild -l %s -L %s  | /odsp/bin/odsp-cli',  # lun重建到快照
        ('l', 2, 'yes'): 'echo snapshot row rebuild -l %s -i %s | /odsp/bin/odsp-cli',  # lun重建到父对象时间点

        ('g', 1, 'no'): 'echo snapshot row rebuild -g %s  | /odsp/bin/odsp-cli',  # group重建到父对象
        ('g', 2, 'no'): 'echo snapshot row rebuild -g %s -G %s  | /odsp/bin/odsp-cli',  # group重建到快照组
        ('g', 2, 'yes'): 'echo snapshot row rebuild -g %s -i %s | /odsp/bin/odsp-cli'  # group重建到父对象时间点
    }

    # 判断输入的最后一个参数是不是数字，如果是数字就是时间点重建
    isPoint = 'no'
    for arg in args:
        isPoint = 'yes' if func.paramType(arg) == 'number' else 'no'  # 这里实际只要判断到最后一个是不是数字就可以了

    cmd = cmd_dict[func.isGroup(args[0]), len(args), isPoint] % args
    print(con.cmdResult(cmd) + "%s rebuild " % (args[0]) + v.date(),end='')


# 激活
def active(*args):
    cmd_dict = {
        ('l', 1, 'no'): 'echo snapshot row activate -l %s  | /odsp/bin/odsp-cli',  # lun重建到父对象
        ('l', 2, 'no'): 'echo snapshot row activate -l %s -L %s  | /odsp/bin/odsp-cli',  # 快照重建到快照
        ('l', 2, 'yes'): 'echo snapshot row activate -l %s -i %s | /odsp/bin/odsp-cli',  # 快照重建到父对象时间点

        ('g', 1, 'no'): 'echo snapshot row activate -g %s  | /odsp/bin/odsp-cli',  # group重建到父对象
        ('g', 2, 'no'): 'echo snapshot row activate -g %s -G %s  | /odsp/bin/odsp-cli',  # group重建到快照组
        ('g', 2, 'yes'): 'echo snapshot row activate -g %s -i %s | /odsp/bin/odsp-cli'  # group重建到父对象时间点
    }

    isPoint = 'no'
    for arg in args:
        isPoint = 'yes' if func.paramType(arg) == 'number' else 'no'  # 这里实际只要判断到最后一个是不是数字就可以了

    cmd = cmd_dict[func.isGroup(args[0]), len(args), isPoint] % args
    print(con.cmdResult(cmd) + "%s active  " % (args[0]) + v.date(),end='')


# 取消激活
def deActive(local):
    cmd = 'echo snapshot row deactivate -%s %s   | /odsp/bin/odsp-cli' % (func.isGroup(local), local)
    print(con.cmdResult(cmd) + "%s deActive  " % local + v.date(),end='')


# 回滚
def rollback(*args):
    # 字典（是否为组，回滚对象，是否是时间点）
    cmd_dict = {
        ('l', 2, 'no'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -l %s -L %s -f " ', # 回滚到快照
        ('l', 2, 'yes'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -l %s -i %s -f " ', # 回滚到父对象时间点

        ('g', 2, 'no'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -g %s -G %s -f " ', # group回滚到快照组
        ('g', 2, 'yes'): 'echo yes | /odsp/bin/odsp-cli -e "snapshot rollback startforce -g %s -i %s -f " ' # group回滚到父对象时间点
    }
    isPoint = 'no'
    for arg in args:
        isPoint = 'yes' if func.paramType(arg) == 'number' else 'no'  # 这里实际只要判断到最后一个是不是数字就可以了
    cmd = cmd_dict[func.isGroup(args[0]), len(args), isPoint] % args
    print(con.cmdResult(cmd) + "%s start rollback  to %s" % (args[0], args[1]) + v.date(),end='')


# 检查是否存在回滚任务
def cheak_rollbacking(*args):
    while True:
        roll_status = snap.roll_query(args[0])
        if re.search('There is no rollback task', roll_status) is not None:  # 组中没有回滚任务，开始回滚
            rollback(*args)
            break
        elif re.search('Rollbacking', roll_status) is not None: # 组中有成员在回滚，等待1min
            print('【Success】' + "lun rollBacking ")
            time.sleep(60)
        elif re.search('Rollback info List', roll_status) is not None: # 组中有成员在回滚，延迟1min
            print('【Success】' + "group rollBacking ")
            time.sleep(60)
        else:
            print('rollback failed')
            exit(sys.exit())


# 快照资源无效
def invalid(lun, Type):
    cmd = '/odsp/bin/tool/snapshot_row_test %s_invalid  %s ' % (Type, lun)
    con.cmdReturn(cmd)
    print('【success】' + "%s  %s invalid  " % (lun, Type) + v.date(),end='')


if __name__ == '__main__':
    con.connect_device(v.q1_ip[1])
    create_row("AA","B4")
    print()