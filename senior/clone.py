#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re, time
from main import conn as con, Vari as v, function as func
from test_other import server as ser


# 启用克隆--当前数据
def enableCurrent(local, remote):
    # -i表示启用拷贝后其否立刻开始拷贝； -a表示同步后，是否禁用拷贝对； -t 时间点拷贝 -r 快照拷贝
    cmd1 = 'echo clone mgt enable -p %s -d %s -i yes -s LOW -a no | /odsp/bin/odsp-cli' % (local, remote)
    print(con.cmdResult(cmd1) + "%s enable clone  " % local + v.date(), end='')


# 启用克隆--历史数据（时间点和快照）
def enableHistory(local, remote, historyData):
    if func.paramType(historyData) == 'number':
        # -i表示启用拷贝后其否立刻开始拷贝； -a表示同步后，是否禁用拷贝对； -t 时间点拷贝 -r 快照拷贝
        cmd1 = 'echo clone mgt enable -p %s -d %s -i yes -s LOW  -a no -t %s | /odsp/bin/odsp-cli' % (
            local, remote, historyData)
    elif func.paramType(historyData) == 'str':
        cmd1 = 'echo clone mgt enable -p %s -d %s -i yes -s LOW -a no -r %s | /odsp/bin/odsp-cli' % (
            local, remote, historyData)
    else:
        cmd1 = ''
    print(con.cmdResult(cmd1) + "%s enable clone history--%s  " % (local, historyData) + v.date(), end='')


# 开始克隆-正向全量
def startClone_ForwardFull(remote):
    # -o表示forward(默认)/reverse；   -t 表示full/diff(默认)
    cmd1 = 'echo clone mgt start -d %s -t full -o forward | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s start clone  " % (remote) + v.date(), end='')


# 开始克隆-正向全量
def startClone_ForwardDiff(remote):
    cmd1 = 'echo clone mgt start -d %s -t diff -o forward | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s start clone  " % (remote) + v.date(), end='')


# 开始克隆-反向全量
def startClone_RevseFull(remote):
    cmd1 = 'echo clone mgt start -d %s -t full -o reverse | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s start clone  " % (remote) + v.date(), end='')


# 开始克隆-反向差量
def startClone_RevseDiff(remote):
    cmd1 = 'echo clone mgt start -d %s -t diff -o reverse | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s start clone  " % (remote) + v.date(), end='')


# 禁用克隆
def disable(remote):
    cmd1 = 'echo clone mgt disable -d %s -f | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s disable clone  " % remote + v.date(), end='')


# 暂停克隆
def pause(remote):
    cmd1 = 'echo clone mgt pause  -d %s  | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s pause clone  " % (remote) + v.date(), end='')


# 继续克隆
def resume(remote):
    cmd1 = 'echo clone mgt resume  -d %s  | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s resumeclone  " % (remote) + v.date(), end='')


# 停止克隆
def delete(remote):
    cmd1 = 'echo clone mgt delete  -d %s  | /odsp/bin/odsp-cli' % (remote)
    print(con.cmdResult(cmd1) + "%s delete clone  " % (remote) + v.date())


# 获取克隆对的数量
def get_cloneNum():
    cmd1 = 'echo clone mgt getlist   | /odsp/bin/odsp-cli'
    pattern = r"Source LUN Sum: (\w+)"  # 需要匹配的内容
    match = re.search(pattern, con.cmdReturn(cmd1))
    return match.group(1)


# 查询克隆状态
def query(remote):
    # Copy Pause; Copying ; Uncopy ;Copied
    cmd1 = 'echo clone mgt query  -d %s| /odsp/bin/odsp-cli' % (remote)

    pattern = r"Clone Status\s*:\s*(.*?)\s*\n"  # 匹配Clone Status
    match = re.search(pattern, con.cmdReturn(cmd1))
    clone_status = match.group(1)

    print("【Success】%s clone_Status: " % remote + clone_status + "     " + v.date(), end='')
    return clone_status

# # 反复禁用克隆
# def auto_clone(dev_ip, ser_ip):
#     # type: (object, object) -> object
#     # 前两个是P1，后两个是R2
#     # 1）没有克隆组的启用命令行  2）启用克隆前 需要取消关联克隆lun、启用克隆的LUN不能打流量 操作起来比较繁琐 性价比不高 妥善处理
#     local = ['Thin-LUN-0001-R1-231110102437', '	Thin-LUN-0002-R1-231110102437', 'Thin-LUN-0001-R1-231110102712',
#              'Thin-LUN-0002-R1-231110102712']
#     remote = ['Clone-Thin-LUN-0001-R1-231110102437', 'Clone-Thin-LUN-0002-R1-231110102437',
#               'Clone-Thin-LUN-0001-R1-231110102712', 'Clone-Thin-LUN-0002-R1-231110102712']
#     md5_lun = '22 23 24 25'
#     exp_md5 = '45319-711fb-3f1ae-840a9'
#
#     count = 0
#     while True:
#         # 字符串匹配出来的是字符串，所以这里不能写数字0
#         con.connect_device(dev_ip)
#
#         if get_cloneNum() == '0':
#             if count == 0:
#                 print '第一次启用克隆，不需要校验目标LUN的数据！'
#             else:
#                 for i in range(0, len(remote)):
#                     lun.con_Itl(remote[i], dev_ip)
#                 ser.md5Check(ser_ip, md5_lun, exp_md5)
#
#             count = count + 1
#             print count
#
#             # 启用克隆 取消挂载和关联
#             ser.umount(ser_ip, md5_lun)
#             con.connect_device(dev_ip)
#             for i in range(0, len(remote)):
#                 lun.discon_Itl(remote[i], dev_ip)
#
#             for i in range(0, len(remote)):
#                 enable_clone(local[i], remote[i])
#         else:
#             time.sleep(300)

'''
# 获取当前克隆对的数量
def get_cloneNum():
    cmd1 = 'echo localclone mgt getlist  | /odsp/bin/odsp-cli'
    pattern = r"Localclone-pairs Sum: (\w+)"  # 需要匹配的内容
    match = re.search(pattern, con.cmdReturn(cmd1))
    return match.group(1)


# 启用克隆,并完事立刻禁用
def enable_clone(local, remote):
    cmd1 = 'echo localclone mgt enable -m %s -s %s  | /odsp/bin/odsp-cli' % (local, remote)
    cmd2 = 'echo localclone mgt modifyautodisable -l %s -s Immediately | /odsp/bin/odsp-cli' % local
    con.cmdResult(cmd1)
    con.cmdResult(cmd2)
    print "%s enable clone and modify to auto_disbale" % local


# 禁用克隆
def disable_clone(local):
    cmd1 = 'echo localclone mgt disable -l %s -f | /odsp/bin/odsp-cli' % (local)
    print con.cmdResult(cmd1) + "%s disable clone " % (local) + v.date()
'''

if __name__ == '__main__':
    print()
