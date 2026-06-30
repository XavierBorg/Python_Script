#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo
'''
#----------------------------------------------
#---Author     : huangxichao
#---Create     : 2020-5-12
#---Note       : qos相关
#------------------------------

#创建Qos保护下限策略
def create_low_limit_qos_strategy(strategy_name,type_rw,iops,bandwidth,art):
    cmd = 'echo qos strategy create -n %s -i %s -t low_limit -o 1 -a %s -b %s -c %s | /odsp/bin/odsp-cli' % (strategy_name,type_rw,iops,bandwidth,art)
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print ' create_low_limit_qos_strategy failed!'
    else:
        print '   create_low_limit_qos_strategy successfully!'




#添加LUN到Qos策略
def add_lun_to_low_limit_qos_strategy(lun_name,strategy_name):
    cmd = 'echo qos lun enableqos -l %s -q %s | /odsp/bin/odsp-cli'%(lun_name,strategy_name)
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print ' add %s to low_limit_qos_strategy failed!'%lun_name
    else:
        print ' add %s to low_limit_qos_strategy successfully!'%lun_name




#挂起Qos策略
def suspend_low_limit_qos_strategy(strategy_name):
    cmd = 'echo qos strategy suspend -n %s | /odsp/bin/odsp-cli'%strategy_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok,res) == None:
        logger.debug(res)
        print ' suspend_low_limit_qos_strategy failed!'
    else:
        print ' suspend_low_limit_qos_strategy successfully!'
#激活Qos策略
def activate_low_limit_qos_strategy(strategy_name):
    cmd = 'echo qos strategy activate -n %s | /odsp/bin/odsp-cli'%strategy_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print ' activate_low_limit_qos_strategy failed!'
    else:
        print ' activate_low_limit_qos_strategy successfully!'




#从Qos策略移除LUN
def remove_lun_from_low_limit_qos_strategy(lun_name):
    cmd = 'echo qos lun disableqos -l %s | /odsp/bin/odsp-cli'%lun_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'remove %s from_low_limit_qos_strategy failed!' %lun_name
    else:
        print ' remove %s from_low_limit_qos_strategy successfully!'%lun_name


#删除Qos策略
def delete_low_limit_qos_strategy(strategy_name):
    cmd = 'echo qos strategy delete -n %s | /odsp/bin/odsp-cli'% strategy_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'delete_low_limit_qos_strategy failed!'
    else:
        print ' delete_low_limit_qos_strategy successfully!'
'''

if __name__ == '__main__':
    print()