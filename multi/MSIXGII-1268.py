#!/usr/bin/python3
# -*- coding: utf-8 -*-
# 批量启用复制，再禁用复制

import time
from main import conn as con, Vari as v


# 创建100g slua共享lun；并创建100g的快照资源
def create(start_num,end_num,pool):
    for i in range(start_num,end_num+1):
        lun_name = 'Thin-LUN-'+ str(i)
        cmd1 = 'echo lun mgt createthinlun -n %s -p %s -s 100 -m share -u SLUA | /odsp/bin/odsp-cli ' %(lun_name,pool)
        print(con.cmdResult(cmd1) + "create lun:  %s  " % lun_name + v.date(), end=' ')

        cmd2 = 'echo snapshot resource rowcreate -l %s -s 100GB  | /odsp/bin/odsp-cli' % (lun_name)
        print(con.cmdResult(cmd2) + "snap resource create: %s  " % lun_name + v.date(), end=' ')


# 删除lun
def delete(start_num,end_num):
    for i in range(start_num, end_num + 1):
        lun_name = 'Thin-LUN-' + str(i)
        cmd1 = 'echo snapshot resource delete -l %s | /odsp/bin/odsp-cli' % (lun_name)
        print(con.cmdResult(cmd1) + "snap resource delete: %s  " % lun_name + v.date(), end=' ')

        cmd2 = 'echo  yes | /odsp/bin/odsp-cli -e "lun mgt delete  -n %s"' % (lun_name)
        print(con.cmdResult(cmd2) + "delete lun:  %s  " % lun_name + v.date(), end=' ')


# 启用本地异步复制 (pri_num：起始主lun；  repli_num:起始副本lun;  num：启用复制对总数目)
def enable_repli(pri_num,repli_num , num):
    for i in range(0, num):
        pri_lun = 'Thin-LUN-'+ str(i + pri_num)
        repli_lun = 'Thin-LUN-' + str(i + repli_num )
        cmd = 'echo replication mgt fcenable -l %s  -r %s -m async -S no| /odsp/bin/odsp-cli' % (pri_lun, repli_lun)
        print(con.cmdResult(cmd) + "%s enable repli to %s  " % (pri_lun, repli_lun) + v.date(), end=' ')


# 禁用复制
def disable_repli(pri_num,repli_num , num):
    for i in range(0, num):
        pri_lun = 'Thin-LUN-'+ str(i + pri_num)
        repli_lun = 'Thin-LUN-' + str(i + repli_num )
        cmd = 'echo replication mgt disable -l %s  -r %s | /odsp/bin/odsp-cli' % (pri_lun, repli_lun)
        print(con.cmdResult(cmd) + "%s disable repli to %s  " % (pri_lun, repli_lun) + v.date(), end=' ')


if __name__ == '__main__':
    con.connect_device(v.q2_ip[1])
    count = 0
    while True:
        count = count + 1
        print (count)
        # 创建100个lun: Thin-LUN-1到Thin-LUN-100
        create(1,100,'Pool-1')
        # 缺陷：没有判断主和副本slua 的初始粒度所属，可能会有一样的情况，导致踩不到切副本所属。
        # 规避方法：创建lun一般是按顺序排列初始粒度所属，只要主和副本开始相差不是4的倍数即可，例如 enable_repli(1,6,5)中，（6-1）/4!=0
        enable_repli(1,51,50)
        print()

        time.sleep(30)
        disable_repli(1,51,50)
        delete(1,100)
        print()
        break












