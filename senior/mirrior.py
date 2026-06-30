#!/usr/bin/python3
# -*- coding: utf-8 -*-
from main import conn as con, Vari as v, function as func


# 启用本地镜像
def en_locMir(local, remote):
    paramType = func.paramType(local)
    # 字符串
    if paramType == 'str':
        cmd1 = 'echo localmirror mgt enable -m %s -s %s  | /odsp/bin/odsp-cli' % (local, remote)
        print(con.cmdResult(cmd1) + "%s enable local mirror  " % local + v.date(), end=' ')
    # 数组
    elif paramType == 'list':
        for i in range(0, len(local)):
            cmd1 = 'echo localmirror mgt enable -m %s -s %s  | /odsp/bin/odsp-cli' % (local[i], remote[i])
            print(con.cmdResult(cmd1) + "%s enable local mirror  " % local[i] + v.date(), end=' ')
    else:
        con.stopScript()


# 禁用本地镜像
def dis_locMir(local):
    cmd1 = 'echo localmirror mgt disable -r %s -f | /odsp/bin/odsp-cli' % local
    print(con.cmdResult(cmd1) + "%s disable local mirror " % local + v.date(), end=' ')


''' 用起来了再改
# 挂起本地镜像
def suspend_locMir(local):
    cmd = 'echo localmirror mgt suspend -l %s | /odsp/bin/odsp-cli' % (lun_name_master)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '  suspend localmirror pairs for %s failed!' % lun_name_master
    else:
        print '    suspend localmirror pairs for %s successfully!' % lun_name_master


# 恢复本地镜像
def resume_local_mirror(lun_name_master):
    cmd = 'echo localmirror mgt resume -l %s | /odsp/bin/odsp-cli' % (lun_name_master)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '  resume localmirror pairs for %s failed!' % lun_name_master
    else:
        print '    resume localmirror pairs for %s successfully!' % lun_name_master


# 禁用本地镜像
def disable_local_mirror(lun_name_master):
    cmd = 'echo localmirror mgt disable -r %s | /odsp/bin/odsp-cli' % lun_name_master
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '  disable localmirror pairs for  %s failed!' % lun_name_master
    else:
        print '  disable localmirror pairs for  %s successfully!' % lun_name_master
'''