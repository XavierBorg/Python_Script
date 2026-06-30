#!/usr/bin/python3
# -*- coding: utf-8 -*-
# 基本管理功能：启用禁用| 挂起恢复| 查询| 强制上线| 修改流控| 修改cache反转开关
import re, time
from main import conn as con, Vari as v, function as func
from pop import HA as ha


# 查询同步状态，直到全部同步
def querySyn():
    while True:
        cmd = 'echo mirror mgt getlist  | /odsp/bin/odsp-cli'  # 查询所有镜像情况
        res = con.cmdReturn(cmd)

        # 获取所有双活对数目，与已同步对数做比较
        mirror_sts = re.findall('Local Mirror Status:\s+(\S+)', res)
        synczed_num = mirror_sts.count("Synchronized")  # 获取已同步的数量
        mirror_num = int('.'.join(re.findall('Mirrors Sum:\s+(\S+)', res)))  # 获取所有双活对数
        if synczed_num != mirror_num:  # 判断是否已经所有都同步
            print("Not all synchronized！ synczed: %s   mirror: %s " % (synczed_num, mirror_num))
            time.sleep(300)  # 5min检查一次
            continue
        else:
            print("All  synchronized！ synczed: %s   mirror: %s " % (synczed_num, mirror_num))
            break


# ----------------------

# 启用双活
def enableDual(local, remote):
    # 需要修改 -n 对端的uuid
    cmd1 = 'echo mirror mgt enable -l %s -n 0x00b34203-e2a40051-b4c23971-cd8fc38c -r %s  | /odsp/bin/odsp-cli' % (
        local, remote)  # 修改
    print(con.cmdResult(cmd1) + "%s enable dual-active  " % local + v.date(), end=' ')


# 禁用双活
def disableDual(local):
    cmd1 = 'echo mirror mgt disable -l %s | /odsp/bin/odsp-cli' % local
    print(con.cmdResult(cmd1) + "%s disble_double  " % local + v.date(), end=' ')


# 双活挂起
def suspand(lunName):
    paramType = func.paramType(lunName)
    # 字符串
    if paramType == 'str':
        cmd = 'echo mirror mgt suspend -%s %s -f | /odsp/bin/odsp-cli' % (func.isGroup(lunName), lunName)
        print(con.cmdResult(cmd) + "%s mirror suspand  " % lunName + v.date(), end=' ')
    # 数组
    elif paramType == 'list':
        for i in range(0, len(lunName)):
            cmd = 'echo snapshot row delete -%s %s | /odsp/bin/odsp-cli' % (func.isGroup(lunName[i]), lunName[i])
            print(con.cmdResult(cmd) + "%s mirror suspand  " % lunName[i] + v.date(), end=' ')
    else:
        con.stopScript()


# 双活恢复
def resume(lunName):
    paramType = func.paramType(lunName)
    # 字符串
    if paramType == 'str':
        cmd = 'echo mirror mgt resume -%s %s -f | /odsp/bin/odsp-cli' % (func.isGroup(lunName), lunName)
        print(con.cmdResult(cmd) + "%s mirror resume  " % lunName + v.date(), end=' ')
    # 数组
    elif paramType == 'list':
        for i in range(0, len(lunName)):
            cmd = 'echo mirror mgt resume -%s %s | /odsp/bin/odsp-cli' % (func.isGroup(lunName[i]), lunName[i])
            print(con.cmdResult(cmd) + "%s mirror resume  " % lunName[i] + v.date(), end=' ')
    else:
        con.stopScript()


# 强制上线
def force_online(lunName):
    for i in range(0, len(lunName)):
        cmd1 = 'echo  mirror mgt online -l  %s  | /odsp/bin/odsp-cli' % lunName[i]
        print(con.cmdResult(cmd1) + "%s mirror online  " % lunName[i] + v.date(), end=' ')


# 修改流控(非组)
def flow_modify(local, remote):
    cmd1 = 'echo flowctl mgt modify -l  %s -L  %s -t M  -r 1024   | /odsp/bin/odsp-cli' % (local, remote)  # 修改
    print(con.cmdResult(cmd1) + "%s flow shift  " % local + v.date(), end=' ')


# 修改cache反转开关
def cacheSwap_modify(option):
    cmd1 = 'echo  mirror global modifycacheswap -c  %s | /odsp/bin/odsp-cli' % option  # 修改
    print(con.cmdResult(cmd1) + "cacheswap %s  " % option + v.date(), end=' ')

'''
def query_sdas():
    cmd = 'echo sdas mgt query| /odsp/bin/odsp-cli' 
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    print res
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
 
        
#启用简化四控LUN 
def enable_one_data(lun):
    cmd = 'echo mirror mgt create4ctllun -l %s| /odsp/bin/odsp-cli' % lun
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    create 4ctllun %s failed!' % lun        
    else:
        print '    create 4ctllun  %s  successfully!' % lun

#启用镜像  
def enable_mirror(lun):
    cmd = 'echo mirror mgt createdalun -l %s| /odsp/bin/odsp-cli' % lun
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    enable mirror %s failed!' % lun        
    else:
        print '    enable mirror %s  successfully!' % lun
#禁用镜像  
def disable_mirror(lun):
    cmd = 'echo mirror mgt disable -l %s| /odsp/bin/odsp-cli' % lun
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    disable mirror %s failed!' % lun        
    else:
        print '    disable mirror %s  successfully!' % lun

#swap镜像  
def swap_mirror(lun):
    cmd = 'echo mirror mgt swap -m %s| /odsp/bin/odsp-cli' % lun
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    swap mirror %s failed!' % lun        
    else:
        print '    swap mirror %s  successfully!' % lun
        
#修改路径策略 dual-optimal、single-optimal
def modify_mirror_path(lun, path):
    cmd = 'echo mirror mgt modifypath -l %s -p %s| /odsp/bin/odsp-cli' % (lun, path)
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    time.sleep(2)
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'modify mirror:%s to %s failed!' % (lun, path)        
    else:
        print 'modify mirror:%s to %s successfully!' % (lun, path) 
        
#查询当前使用数据链路
def query_data_link(lun):
    cmd = 'echo mirror mgt query -l %s | /odsp/bin/odsp-cli' % (lun)
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    print res
    time.sleep(2)
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'modify mirror:%s to %s failed!' % (lun, path)        
    else:
        print 'modify mirror:%s to %s successfully!' % (lun, path)

'''