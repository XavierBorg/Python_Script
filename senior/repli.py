#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re
from main import conn as con, Vari as v, function as func

#
# 启用同步复制(不扫描,不加密压缩)
def enable_syncRepli(local, remote,dev_uuid=None):
    # 启用复制前需要提先创建 源LUN和副本LUN以及快照资源
    cmd = 'echo replication mgt fcenable -l %s  -r %s -m  sync -S no %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "%s enable sync repli to %s  " % (remote, remote) + v.date(), end=' ')

# 启用异步复制(不扫描，不加密压缩)
def enable_asyncRepli(local, remote,dev_uuid=None):
    cmd = 'echo replication mgt fcenable -l %s  -r %s -m  async -S no %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "%s enable async repli to %s  " % (remote, remote) + v.date(), end=' ')

# 禁用复制--删除副本
def disable_Repli_delete(local, remote,dev_uuid=None):
    cmd = 'echo replication mgt disable -l %s  -r %s -a  delete %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "disable repli ,delete remote lun,repli: %s to %s  " % (remote, remote) + v.date(), end=' ')

# 禁用复制--提升副本(不支持回滚)
def disable_Repli_promote(local, remote,dev_uuid=None):
    cmd = 'echo replication mgt disable -l %s  -r %s -a  promote %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "disable repli ,promote remote lun,repli: %s to %s " % (remote, remote) + v.date(), end=' ')

# 开始复制对
def start_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt startreplicate -l %s -r %s %s  | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "start  repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 暂停复制对
def pause_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt pausereplicate -l %s -r %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "pause  repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 开始扫描复制
def startScan_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt startscan -l %s -r %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "start scan repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 暂停扫描复制对
def stopScan_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt stopscan -l %s -r %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "stop scan repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 复制反转
def swap_Repli(loacl, remote,dev_uuid=None):
    # 1、l是副本，r是主LUN 2、仅空闲状态且无差异支持反转，新建都不行
    cmd1 = 'echo replication mgt swap -l %s -r %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "swap repli  ,repli：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 主备切换（active, standby）
def modify_Repli_role(loacl, remote,role,dev_uuid=None):
    cmd1 = 'echo replication mgt switch -l %s -r %s -t %s %s | /odsp/bin/odsp-cli' % (loacl, remote,role,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "switch repli role to %s ,repli：%s to %s " % (role,loacl,remote) + v.date(), end=' ')

# 复制模式切换
def modify_Repli_mode(loacl, remote,mode,dev_uuid=None):
    cmd1 = 'echo replication mgt modifymode -l %s -r %s -m %s %s | /odsp/bin/odsp-cli' % (loacl, remote,mode,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "modify repli mode  to %s ,repli：%s to %s " % (mode,loacl,remote) + v.date(), end=' ')

# 复制分离
def split_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt split -l %s -r %s  %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "split repli mode,repli：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 复制恢复
def resume_Repli(loacl, remote,mode,dev_uuid=None):
    # mode：reverse,forward
    cmd1 = 'echo replication mgt resume -l %s -r %s -d %s %s | /odsp/bin/odsp-cli' % (loacl, remote,mode,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "resume repli, mode: %s  ,repli：%s to %s " % (mode,loacl,remote) + v.date(), end=' ')

# 查询复制
def query_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt query -l %s -r %s  %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    res = con.cmdReturn(cmd1)
    print("query replicate %s to %s  " % (loacl, remote) + v.date(), end=' ')
    return res

# ----------   下面是组复制功能  --------------

# 启用同步复制(不扫描,不加密压缩)
def enable_group_syncRepli(local, remote,dev_uuid=None):
    # 启用复制前需要提先创建 源LUN和副本LUN以及快照资源
    cmd = 'echo replication mgt fcenable -L %s  -R %s -m  sync -S no %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "%s enable sync repli to %s  " % (remote, remote) + v.date(), end=' ')

# 启用异步复制(不扫描，不加密压缩)
def enable_group_asyncRepli(local, remote,dev_uuid=None):
    cmd = 'echo replication mgt fcenable -L %s  -R %s -m  async -S no %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "%s enable async repli to %s  " % (remote, remote) + v.date(), end=' ')

# 禁用复制--删除副本
def disable_group_Repli_delete(local, remote,dev_uuid=None):
    cmd = 'echo replication mgt disable -L %s  -R %s -a  delete %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "disable repli ,delete remote lun,repli: %s to %s  " % (remote, remote) + v.date(), end=' ')

# 禁用复制--提升副本(不支持回滚)
def disable_group_Repli_promote(local, remote,dev_uuid=None):
    cmd = 'echo replication mgt disable -L %s  -R %s -a  promote %s| /odsp/bin/odsp-cli' % (local, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd) + "disable repli ,promote remote lun,repli: %s to %s " % (remote, remote) + v.date(), end=' ')

# 开始复制对
def start_group_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt startreplicate -L %s -R %s %s  | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "start  repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 暂停复制对
def pause_group_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt pausereplicate -L %s -R %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "pause  repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 开始扫描复制
def startScan_group_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt startscan -L %s -R %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "start scan repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 暂停扫描复制对
def stopScan_group_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt stopscan -L %s -R %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "stop scan repli ：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 复制反转
def swap_group_Repli(loacl, remote,dev_uuid=None):
    # 1、l是副本，r是主LUN 2、仅空闲状态且无差异支持反转，新建都不行
    cmd1 = 'echo replication mgt swap -L %s -R %s %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "swap repli  ,repli：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 主备切换（active, standby）
def modify_group_Repli_role(loacl, remote,role,dev_uuid=None):
    cmd1 = 'echo replication mgt switch -L %s -R %s -t %s %s | /odsp/bin/odsp-cli' % (loacl, remote,role,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "switch repli role to %s ,repli：%s to %s " % (role,loacl,remote) + v.date(), end=' ')

# 复制模式切换
def modify_group_Repli_mode(loacl, remote,mode,dev_uuid=None):
    cmd1 = 'echo replication mgt modifymode -L %s -R %s -m %s %s | /odsp/bin/odsp-cli' % (loacl, remote,mode,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "modify repli mode  to %s ,repli：%s to %s " % (mode,loacl,remote) + v.date(), end=' ')

# 复制分离
def split_group_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt split -L %s -R %s  %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "split repli mode,repli：%s to %s " % (loacl,remote) + v.date(), end=' ')

# 复制恢复
def resume_group_Repli(loacl, remote,mode,dev_uuid=None):
    # mode：reverse,forward
    cmd1 = 'echo replication mgt resume -L %s -R %s -d %s %s | /odsp/bin/odsp-cli' % (loacl, remote,mode,func.getUUID(dev_uuid))
    print(con.cmdResult(cmd1) + "resume repli, mode: %s  ,repli：%s to %s " % (mode,loacl,remote) + v.date(), end=' ')

# 查询复制
def query_group_Repli(loacl, remote,dev_uuid=None):
    cmd1 = 'echo replication mgt query -L %s -R %s  %s | /odsp/bin/odsp-cli' % (loacl, remote,func.getUUID(dev_uuid))
    res = con.cmdReturn(cmd1)
    print("query replicate %s to %s  " % (loacl, remote) + v.date(), end=' ')
    return res

# ------下面是一个其他功能--------
# 查询组成员idle个数是否等于lun的个数
def cheak_Status(loacl, remote, status):
    text = query_group_Repli(loacl, remote).decode('utf-8')
    # 正则表达式匹配LUNs Sum后的数字，以及[LUN Replication Status List]下status的数量
    luns_sum_pattern = r"LUNs Sum: (\d+)"
    status_pattern = r"[LUN Replication Status List]:(.*?)Command completed successfully"

    # 使用正则表达式查找LUNs Sum 和 所要查找的lun状态
    luns_sum_match = re.search(luns_sum_pattern, text)
    idle_match = re.search(status_pattern, text, re.DOTALL)

    # 计算status的数量
    if luns_sum_match and idle_match:
        luns_sum = int(luns_sum_match.group(1))
        text1 = idle_match.group(1)
        count = len(re.findall(r"%s" % status, text1))

        # 比较status的数量是否等于LUNs Sum指定的数量
        if count == luns_sum:
            print(f"相等。LUNs Sum:{luns_sum}，%s数量:{count}" % status)
            return 'equal'
        else:
            print(f"不相等。LUNs Sum:{luns_sum}，%s数量:{count}" % status)
            return 'notEqual'
    else:
        print("在文本中未能找到LUNs Sum或LUN Replication Status List。")

'''
一些备用的命令
修改策略：cmd = '/odsp/bin/odsp-cli <<< \'replication strategy modify -l %s -r %s -s "%s" -i %s\'' % (local, remote, "2026-02-06 10:46:00", "30m")  # 这个时间需要作为双引入输入
'''

if __name__ == '__main__':
    print()



