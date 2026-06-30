#!/usr/bin/python2.7
# -*- coding: utf-8 -*-

import os
import re
import paramiko
import time
import sys
import socket
import logging
import string
import threading
import random

sp1_ip = "172.25.242.51"
sp2_ip = "172.25.242.52"
server1_ip = "172.25.137.101"
server2_ip = "172.25.101.76"

env = '''export AXIS2C_HOME=/odsp/webservice/axis;
         export LD_LIBRARY_PATH=/odsp/lib/running:/odsp/webservice/axis/lib:/usr/local/lib:/odsp/net-snmp/lib;
      '''

s_s_s_s = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : single
SP4 HA Running Status  : single'''

i_d_s_s = '''
SP1 HA Running Status  : idle
SP2 HA Running Status  : double
SP3 HA Running Status  : single
SP4 HA Running Status  : single'''

d_i_s_s = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : idle
SP3 HA Running Status  : single
SP4 HA Running Status  : single'''

s_s_i_d = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : idle
SP4 HA Running Status  : double'''

s_s_d_i = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : double
SP4 HA Running Status  : idle'''

cmd_ok = "Command completed successfully"

rebuild = "Rebuild Status: N/A"

balance = "Balance Status: balancing"

convert = "Disk to dsu Status: Converting"

DSUredundancy = "Is DSU-Redundancy: Yes"

# ssh连接初始化
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
paramiko.util.log_to_file("filename.log")


def ssh_exec_timeout(cmd, sec):
    tran = ssh.get_transport()
    chan = tran.open_session()
    chan.settimeout(sec)
    chan.exec_command(cmd)


# --------------------------------------------
# *************生成ST_LOG日志*****************
# --------------------------------------------
logger = logging.getLogger("LOG")
logger.setLevel(logging.DEBUG)
ch = logging.FileHandler(('ST_LOG_') + time.strftime('%Y%m%d%H%M%S'))
ch.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
ch.setFormatter(formatter)
logger.addHandler(ch)


# ---------------------------------------------
# *****************连接设备********************
# ---------------------------------------------
def connect_device(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='sp-cc123')
        return 'ok'
        logger.info("connect ok")
    except paramiko.AuthenticationException:
        print("Can't connect device for authentication failed!")
        return 'err'
        logger.debug("Can't connect device for authentication failed!")
    except socket.error:
        print("Can't connect device for unable reach server!")
        return 'err'
        logger.debug("Can't connect device for unable reach server!")


def disconnect_device():
    ssh.close()


def connect_device_ok(ip_addr):
    print("try to connect device" + time.strftime('%Y%m%d%H%M%S'))
    while True:
        res = connect_device(ip_addr)
        if res == 'err':
            continue
        else:
            break


# **************HA自动恢复设置******************
def ha_set(ip_addr, act):
    print("set ha auto recover enable or disable" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("set ha auto recover enable or disable")
    connect_device_ok(ip_addr)
    cmd = ('echo ha mgt modify -a %s | /odsp/bin/odsp-cli' % act)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read().decode('utf-8')
    logger.debug(res)
    disconnect_device()


# **************HA手动恢复******************
def ha_recover(ip_addr, sp):
    print("recover sp" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("recover sp")
    connect_device_ok(ip_addr)
    cmd = ('echo ha mgt recover -i %s | /odsp/bin/odsp-cli' % sp)
    logger.debug(cmd)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read().decode('utf-8')
    logger.debug(res)
    disconnect_device()


# 启用/禁用全局空白盘热备
def globalspare_set(ip_addr, act):
    print("set raid global spare enable or disable" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("set raid global spare enable or disable")
    connect_device_ok(ip_addr)
    cmd = ('echo raid unuseddiskspare %s | /odsp/bin/odsp-cli' % act)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read().decode('utf-8')
    logger.debug(res)
    disconnect_device()


# 拔插磁盘**********************


# ****************下电磁盘**********************
def remove_disk(ip_addr, disk_list):
    print("remove disk" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("remove disk")
    connect_device_ok(ip_addr)
    for disk in disk_list:
        cmd = ('echo disk mgt safe_remove -d %s| /odsp/bin/odsp-cli' % disk)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        res = stdout.read().decode('utf-8')
        logger.debug(res)
        time.sleep(10)
    disconnect_device()


# ****************上电磁盘**********************
def add_disk(ip_addr, disk_list):
    print("add disk" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("add disk")
    connect_device_ok(ip_addr)
    for disk in disk_list:
        cmd = ('echo disk mgt add -d %s| /odsp/bin/odsp-cli' % disk)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        res = stdout.read().decode('utf-8')
        logger.debug(res)
        time.sleep(5)
    disconnect_device()


# ***************Reset DSU*******************
def resetdsu(ip_addr, dsu_list):
    print("sp resetdsu" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("sp resetdsu")
    connect_device_ok(ip_addr)
    for dsu in dsu_list:
        cmd = ('echo update mgt resetdsu -d %s -e all | /odsp/bin/odsp-cli' % dsu)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        res = stdout.read().decode('utf-8')
        logger.debug(res)
    disconnect_device()


# ----------------------------------------------
# ****************raid是否在重建完成******************
# ----------------------------------------------
def raid_rebuild_status(ip_addr, raid_name):
    print("Check RAID rebuilding status" + time.strftime('%Y%m%d%H%M%S'))
    connect_device_ok(ip_addr)
    while True:
        cmd = ('echo raid rebuild query -n %s | /odsp/bin/odsp-cli' % raid_name)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        logger.debug(info)
        if re.search(rebuild, info) == None:
            time.sleep(30)
            print("1" + time.strftime('%Y%m%d%H%M%S'))
            continue
        else:
            print("2" + time.strftime('%Y%m%d%H%M%S'))
            break
    disconnect_device()


# ----------------------------------------------
# ****************raid是否在均衡******************
# ----------------------------------------------
def raid_balance_status(ip_addr, raid_name):
    print("Check RAID balancing status" + time.strftime('%Y%m%d%H%M%S'))
    connect_device_ok(ip_addr)
    while True:
        cmd = ('echo raid rebuild query -n %s | /odsp/bin/odsp-cli' % raid_name)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        logger.debug(info)
        if re.search(balance, info) == None:
            time.sleep(30)
            print("1" + time.strftime('%Y%m%d%H%M%S'))
            continue
        else:
            print("2" + time.strftime('%Y%m%d%H%M%S'))
            break
    disconnect_device()


# ----------------------------------------------
# ****************raid是否在盘框恢复******************
# ----------------------------------------------
def raid_convert_status(ip_addr, raid_name):
    print("Check RAID convert status" + time.strftime('%Y%m%d%H%M%S'))
    connect_device_ok(ip_addr)
    while True:
        cmd = ('echo raid rebuild query -n %s | /odsp/bin/odsp-cli' % raid_name)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        logger.debug(info)
        if re.search(convert, info) == None:
            time.sleep(30)
            print("1" + time.strftime('%Y%m%d%H%M%S'))
            continue
        else:
            print("2" + time.strftime('%Y%m%d%H%M%S'))
            break
    disconnect_device()


# ----------------------------------------------
# ****************修改RAID冗余策略 ******************
# ----------------------------------------------
def modify_raid_redundancy_strategy(ip_addr, raid_list, strategy):
    print("modify raid redundancy stratege" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("modify raid redundancy stratege")
    connect_device_ok(ip_addr)
    for raid in raid_list:
        cmd = ('echo raid mgt redundancy_strategy_change -n %s -c %s | /odsp/bin/odsp-cli' % (raid, strategy))
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        res = stdout.read().decode('utf-8')
        logger.debug(res)
    disconnect_device()


# ----------------------------------------------
# ****************RAID框级冗余状态确认 ******************
# ----------------------------------------------
def raid_dsu_redundancy_confirm(ip_addr, raid):
    print(" confirm raid dsu redundancy state" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("confirm raid dsu redundancy state")
    connect_device_ok(ip_addr)
    while True:
        cmd = ('echo raid mgt query -n %s | /odsp/bin/odsp-cli' % raid)
        logger.debug(cmd)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        logger.debug(info)
        if re.search(DSUredundancy, info) == None:
            time.sleep(10)
            print("1" + time.strftime('%Y%m%d%H%M%S'))
            continue
        else:
            print("2" + time.strftime('%Y%m%d%H%M%S'))
            break
    disconnect_device()


# --------------------------------------------------
# *****************接管恢复操作*********************
# --------------------------------------------------

# *****************定义死机************************
def ssh_exec_timeout(cmd, sec):
    tran = ssh.get_transport()
    chan = tran.open_session()
    chan.settimeout(sec)
    chan.exec_command(cmd)


def system_dead():
    cmd = 'echo c >/proc/sysrq-trigger'
    try:
        ssh_exec_timeout(cmd, 10)
    except socket.error:
        pass


# ***************重启、死机、下电一端***************
def takeover_sp(sp, mode, sp_one):
    connect_device_ok(sp)
    # 启用HA自动恢复，确保能恢复到S-S
    # cmd =('echo ha mgt modify -a enable | /odsp/bin/odsp-cli')
    # stdin,stdout,stderr = ssh.exec_command(env + cmd)
    # res = stdout.read().decode('utf-8')

    if mode == 'reboot':
        print("reboot one sp" + time.strftime('%Y%m%d%H%M%S'))
        logger.info("reboot one sp")
        cmd = ('echo system mgt reboot -s %s | /odsp/bin/odsp-cli' % sp_one)
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
    elif mode == 'dead':
        print("dead one sp" + time.strftime('%Y%m%d%H%M%S'))
        logger.info("dead one sp")
        system_dead()
    elif mode == 'all':
        print("reboot all sp" + time.strftime('%Y%m%d%H%M%S'))
        logger.info("reboot all sp")
        cmd = 'echo system mgt reboot -s all | /odsp/bin/odsp-cli'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
    elif mode == 'HW':
        print("HW down one sp" + time.strftime('%Y%m%d%H%M%S'))
        logger.info("HW down one sp")
        cmd = 'HWManager -t -oppwrctl -foff'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
    else:
        print("NT is Down" + time.strftime('%Y%m%d%H%M%S'))
        logger.info("NT is Down")
        cmd = 'echo 12 > /proc/nt/endis_nt'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
    disconnect_device()

    time.sleep(600)
    print("SP restart and auto recover" + time.strftime('%Y%m%d%H%M%S'))
    logger.info("SP restart and auto recover")
    connect_device_ok(sp)
    while True:
        cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        if re.search(s_s, info) == None:
            time.sleep(30)
            continue
        else:
            break
    disconnect_device()


# ***********设置ha状态***************
def ha_auto_recover(sp, status):
    print('set the ha auto recover disable')
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt modify -a %s | /odsp/bin/odsp-cli' % (status)
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(cmd_ok, info) == None:
                logger.debug(info)
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********手动恢复ha***************
def ha_manual_recover(sp, sp_name):
    print('set the ha manual recover ')
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt recover -i %s | /odsp/bin/odsp-cli' % (sp_name)
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(cmd_ok, info) == None:
                logger.debug(info)
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********查询HA是否S-S-S-S***************
def dev_should_be_s_s_s_s(sp):
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(s_s_s_s, info) == None:
                logger.debug(info)
                print("ha is not single_single : " + time.strftime('%Y-%m-%d %H:%M:%S'))
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********查询HA是否I-D-S-S***************
def dev_should_be_i_d_s_s(sp):
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(i_d_s_s, info) == None:
                logger.debug(info)
                print("ha is not single_single : " + time.strftime('%Y-%m-%d %H:%M:%S'))
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********查询HA是否D-I-S-S***************
def dev_should_be_d_i_s_s(sp):
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(d_i_s_s, info) == None:
                logger.debug(info)
                # print "ha is not single_single : " + time.strftime('%Y-%m-%d %H:%M:%S')
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********查询HA是否S-S-I-D***************
def dev_should_be_s_s_i_d(sp):
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(s_s_i_d, info) == None:
                logger.debug(info)
                # print "ha is not single_single : " + time.strftime('%Y-%m-%d %H:%M:%S')
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********查询HA是否S-S-D-I***************
def dev_should_be_s_s_d_i(sp):
    while True:
        try:
            connect_device(sp)
            cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
            stdin, stdout, stderr = ssh.exec_command(env + cmd)
            info = stdout.read().decode('utf-8')
            if re.search(s_s_d_i, info) == None:
                logger.debug(info)
                # print "ha is not single_single : " + time.strftime('%Y-%m-%d %H:%M:%S')
                continue
            else:
                break
        except:
            pass
        finally:
            disconnect_device()


# ***********接管SP**************
def operate_takeover_SP(sp, sp_name):
    ha_auto_recover(sp1_ip, 'disable')

    print(sp_name + ' will be takeovered ')
    print(sp_name + ' will be takeovered ' + time.strftime('%Y-%m-%d %H:%M:%S'))

    connect_device(sp)
    cmd = 'echo  ha mgt takeover -t %s |/odsp/bin/odsp-cli' % (sp_name)
    try:
        ssh_exec_timeout(env + cmd, 10)
    except socket.error:
        pass
    time.sleep(300)

    print('SP start successfully!')
    disconnect_device()
    time.sleep(30)


def sp_three_reboot(sp_ip, name1, name2, name3):
    ha_auto_recover(sp_ip, 'enable')
    print('STEP1 : SP reboot')
    connect_device(sp_ip)
    print("sp will reboot : " + time.strftime('%Y%m%d%H%M%S'))
    cmd = 'echo system mgt reboot -s %s,%s,%s| /odsp/bin/odsp-cli' % (name1, name2, name3)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read().decode('utf-8')
    if re.search(cmd_ok, res) == None:
        print('sp reboot error!')
        print(res)
        print(time.strftime('%Y%m%d%H%M%S'))
        disconnect_device()
        sys.exit()
    disconnect_device()
    time.sleep(1500)

    print('STEP2 : SP restart and auto recover')

    connect_device(sp_ip)
    while True:
        cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        if re.search(s_s_s_s, info) == None:
            continue
        else:
            break
    disconnect_device()


def sp_two_reboot(sp_ip, name1, name2):
    ha_auto_recover(sp_ip, 'enable')
    print('STEP1 : SP reboot')
    connect_device(sp_ip)
    print("sp will reboot : " + time.strftime('%Y%m%d%H%M%S'))
    cmd = 'echo system mgt reboot -s %s,%s| /odsp/bin/odsp-cli' % (name1, name2)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read().decode('utf-8')
    if re.search(cmd_ok, res) == None:
        print('sp reboot error!')
        print(res)
        print(time.strftime('%Y%m%d%H%M%S'))
        disconnect_device()
        sys.exit()
    disconnect_device()

    print('STEP2 : SP restart and auto recover')
    time.sleep(600)

    connect_device(sp_ip)
    while True:
        cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        if re.search(s_s_s_s, info) == None:
            continue
        else:
            break
    disconnect_device()


def sp_one_reboot(sp_ip, name1):
    ha_auto_recover(sp_ip, 'enable')
    print('STEP1 : SP reboot')
    connect_device(sp_ip)
    print("sp will reboot : " + time.strftime('%Y%m%d%H%M%S'))
    cmd = 'echo system mgt reboot -s %s| /odsp/bin/odsp-cli' % (name1)
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read().decode('utf-8')
    if re.search(cmd_ok, res) == None:
        print('sp reboot error!')
        print(res)
        print(time.strftime('%Y%m%d%H%M%S'))
        disconnect_device()
        sys.exit()
    disconnect_device()
    time.sleep(60)

    print('STEP2 : SP restart and auto recover')
    time.sleep(300)
    connect_device(sp_ip)
    while True:
        cmd = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
        stdin, stdout, stderr = ssh.exec_command(env + cmd)
        info = stdout.read().decode('utf-8')
        if re.search(s_s_s_s, info) == None:
            continue
        else:
            break
    disconnect_device()


# ----------------------------------------
# **************检查vdbench是否正在运行******************
# ----------------------------------------
def check_vdbench_status(server_ip):
    print('------------ check_vdbench_running_status -------------')
    print('  === check vdbench ' + time.strftime('%Y-%m-%d %H:%M:%S'))
    logger.info(" STEP c：  check vdbench ")
    connect_device(server_ip)
    cmd = 'ps aux | grep vdbench | grep -v "grep"'  ###检测vdbench程序是否在运行
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res1 = stdout.read().decode('utf-8')
    # print res1
    logger.info(res1)
    if re.search("vdbench", res1) == None:
        print("data error")
        sys.exit()  ### 没有运行的vdbench，就退出Python自动化脚本
    print("vdbench run normal")
    disconnect_device()


# ----------------------------------------------
# ****************脚本开始运行******************
# ----------------------------------------------
if __name__ == '__main__':
    disk_list1 = ['1:1:1:6', '1:3:1:8']
    disk_list2 = ['1:2:1:12', '5:2:1:10']
    disk_list3 = ['5:1:1:13']
    disk_list4 = ['5:1:1:10', '5:1:1:18']
    disk_list5 = ['5:2:1:9', '5:1:1:8']
    dsu_list1 = ['8:2:1']
    dsu_list2 = ['8:3:1']
    dsu_list3 = ['8:4:1']
    # disk_list=['1:1:1:2']
    raid_list = ['RAID-0001', 'RAID-0002', 'RAID-0003', 'RAID-0004', 'RAID-0005', 'RAID-0006', 'RAID-0007', 'RAID-0008',
                 'RAID-0009', 'RAID-0010', 'RAID-0011', 'RAID-0012']
    # remove_disk(sp,disk_list)

    # -----------------------------
    # 所有的函数都有一个sp_ip的参数
    # -----------------------------

    tr_count = 0
    while True:
        # 框级冗余RAID reset DSU构造普通重建
        # raid_rebuild_status(sp1_ip,'RAID-0001')
        # time.sleep(3600)
        raid_rebuild_status(sp2_ip, 'RAID-0001')
        raid_dsu_redundancy_confirm(sp2_ip, 'RAID-0001')
        raid_rebuild_status(sp2_ip, 'RAID-0002')
        raid_dsu_redundancy_confirm(sp2_ip, 'RAID-0002')
        check_vdbench_status(server1_ip)
        check_vdbench_status(server2_ip)
        # sp_three_reboot (sp1_ip,"SP2","SP3","SP4")
        # reset 1次可能DSU会出现没掉线的情况，可以执行2遍对同一个DSU reset 2次
        resetdsu(sp2_ip, dsu_list3)
        time.sleep(60)
        resetdsu(sp2_ip, dsu_list3)
        time.sleep(1800)
        # 查询框级冗余RAID重建是否完成，重建后是否恢复为框级冗余
        raid_rebuild_status(sp2_ip, 'RAID-0001')
        raid_dsu_redundancy_confirm(sp2_ip, 'RAID-0001')
        raid_rebuild_status(sp2_ip, 'RAID-0002')
        raid_dsu_redundancy_confirm(sp2_ip, 'RAID-0002')
        check_vdbench_status(server1_ip)
        check_vdbench_status(server2_ip)
        resetdsu(sp2_ip, dsu_list2)
        time.sleep(60)
        resetdsu(sp2_ip, dsu_list2)
        time.sleep(60)
        # 框级冗余RAID reset 其他DSU构造普通重建
        # resetdsu(sp2_ip,dsu_list3)
        # resetdsu(sp1_ip,dsu_list2)
        time.sleep(1800)
        raid_rebuild_status(sp2_ip, 'RAID-0001')
        raid_dsu_redundancy_confirm(sp2_ip, 'RAID-0001')
        raid_rebuild_status(sp2_ip, 'RAID-0002')
        raid_dsu_redundancy_confirm(sp2_ip, 'RAID-0002')
        check_vdbench_status(server1_ip)
        check_vdbench_status(server2_ip)
        time.sleep(120)
        resetdsu(sp2_ip, dsu_list1)
        time.sleep(60)
        resetdsu(sp2_ip, dsu_list1)
        # takeover_sp(sp2_ip,'dead','SP2')
        time.sleep(1800)
        # raid_rebuild_status(sp2_ip,'RAID-0001')
        # raid_dsu_redundancy_confirm(sp2_ip,'RAID-0001')
        # raid_rebuild_status(sp2_ip,'RAID-0002')
        # raid_dsu_redundancy_confirm(sp2_ip,'RAID-0002')
        # check_vdbench_status(server1_ip)
        # check_vdbench_status(server2_ip)
        # time.sleep(120)
        # resetdsu(sp2_ip,dsu_list4)
        # time.sleep(600)
        # 框级冗余RAID拔插磁盘构造RAID局部重建
        # remove_disk(sp1_ip,disk_list5)
        # time.sleep(360)
        # add_disk(sp1_ip2,disk_list5)
        # time.sleep(300)
        # sp_three_reboot (sp3_ip,"SP1","SP2","SP4")
        # raid_rebuild_status(sp2_ip,'RAID-0001')
        # raid_dsu_redundancy_confirm(sp2_ip,'RAID-0001')
        # remove_disk(sp2_ip,disk_list2)
        # time.sleep(2100)
        # sp_three_reboot (sp4_ip,"SP2","SP3","SP1")
        # add_disk(sp2_ip,disk_list2)
        # time.sleep(2100)
        # raid_rebuild_status(sp2_ip,'RAID-0001')
        # raid_dsu_redundancy_confirm(sp2_ip,'RAID-0001')
        # remove_disk(sp2_ip,disk_list3)
        # time.sleep(120)
        # add_disk(sp2_ip,disk_list3)
        # time.sleep(3600)
        # raid_rebuild_status(sp2_ip,'RAID-0001')
        # raid_dsu_redundancy_confirm(sp2_ip,'RAID-0001')
        # remove_disk(sp1_ip,disk_list1)
        # time.sleep(120)
        # add_disk(sp2_ip,disk_list4)
        # time.sleep(3600)
        # raid_rebuild_status(sp2_ip,'RAID-0001')
        # raid_dsu_redundancy_confirm(sp2_ip,'RAID-0001')
        # time.sleep(60)
        tr_count = tr_count + 1
        print(tr_count)
