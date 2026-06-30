#usr/bin/python2.7
# -*- coding: utf-8 -*-
#add by tanglin@2012.6.14

import os
import re
import paramiko
import time
import sys
import socket
import logging

# sp1_ip1 = "172.25.253.174"
# sp1_ip2 = "172.25.253.175"
#
# sp2_ip1 = "172.25.242.66"
# sp2_ip2 = "172.25.242.67"

ip1_sp1 = "172.26.90.51"
ip1_sp2 = "172.26.90.52"
ip1_sp3 = "172.26.90.53"
ip1_sp4 = "172.26.90.54"


server_ip1 = "172.26.101.139"
# server_ip2 = "172.25.105.106"

fc_ip1 = "172.25.8.46"

env = '''export AXIS2C_HOME=/odsp/webservice/axis;
         export LD_LIBRARY_PATH=/odsp/lib/running:/odsp/webservice/axis/lib:/usr/local/lib:/odsp/net-snmp/lib;
      '''

s_s = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single'''

d_i = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : idle'''

i_d = '''
SP1 HA Running Status  : idle
SP2 HA Running Status  : double'''

cmd_ok = "Command completed successfully"

#ssh
#ssh=paramiko.SSHClient()
#ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

#-------------------------------------------------
#**********生成ST_LOG日志*************************
#-------------------------------------------------
logger = logging.getLogger("LOG")
logger.setLevel(logging.DEBUG)
ch = logging.FileHandler(('ST_LOG_') + time.strftime('%Y%m%d%H%M%S'))  
ch.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
ch.setFormatter(formatter)
logger.addHandler(ch)

#ssh连接初始化
ssh=paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())#允许连接不在know_hosts文件中的主机
paramiko.util.log_to_file("filename.log")

def ssh_exec_timeout(cmd,sec):
    tran = ssh.get_transport()
    chan = tran.open_session()
    chan.settimeout(sec)
    chan.exec_command(cmd)
#----------------------------------------
#**************连接设备******************
#----------------------------------------
def connect_device(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='1')
        logger.info("connect ok")
    except paramiko.AuthenticationException:
        print("Can't connect device for authentication failed!")
        logger.debug("Can't connect device for authentication failed!")
    except socket.error:
        print("Can't connect device for unable reach server!")
        logger.debug("Can't connect device for unable reach server!")

def disconnect_device():
    ssh.close()

# ----------------------------------------
# **************连接服务器******************
# ----------------------------------------
def connect_server(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='sp-cc123')
        logger.info("connect ok")
    except paramiko.AuthenticationException:
        print("Can't connect device for authentication failed!")
        logger.debug("Can't connect server_device for authentication failed!")
    except socket.error:
        print("Can't connect device for unable reach server!")
        logger.debug("Can't connect srever_device for unable reach server!")

def disconnect_server():
    ssh.close()

def connect_fc(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='sp-cc123')
        logger.debug("connect ok")
        return 'ok'
    except paramiko.AuthenticationException:
        print("Can't connect device for authentication failed!")
        logger.info("Can't connect device for authentication failed!")
        return 'err'
    except socket.error:
        print("Can't connect device for unable reach server!")
        logger.info("Can't connect device for unable reach server!")
        return 'err'

def disconnect_fc():
    ssh.close()


#**********检查Vdbench流量是否中断*************
def check_vdbench(server_ip):
    connect_server(server_ip)
    cmd = 'ps -ejH | grep vdbench | wc -l'
    stdin, stdout, stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if int(res) <= 3:
        flag = 0
    else:
        flag = 1
    return flag
    disconnect_server()

def connect_arbiter(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='sp-cc123')# sp-cc123
        logger.info("connect ok")
    except paramiko.AuthenticationException:
        print("Can't connect device for authentication failed!")
        logger.debug("Can't connect device for authentication failed!")
    except socket.error:
        print("Can't connect device for unable reach server!")
        logger.debug("Can't connect device for unable reach server!")

def disconnect_arbiter():
    ssh.close()

def metarecycle(sp, pool_name):
    print(("Start  recover space -%s time:" + time.strftime('%Y-%m-%d %H:%M:%S')) % type)
    connect_device(sp)
    c1 = ('date;(echo "hide"; sleep 2; echo "wvu7G55U"; sleep 2; echo "datareduction pool rebuildrmap -p %s";echo "datareduction pool metarecycle -p %s") | /odsp/bin/odsp-cli' % (pool_name,pool_name))
    c2 = ('(echo "hide"; sleep 2; echo "wvu7G55U"; sleep 2; echo "datareduction pool metarecycle -p %s") | /odsp/bin/odsp-cli' % pool_name)
    stdin, stdout, stderr = ssh.exec_command(env + c1)
    res1 = stdout.read().decode('utf-8')
    print(res1)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res2 = stdout.read().decode('utf-8')
    print(res2)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res3 = stdout.read().decode('utf-8')
    print(res3)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res4 = stdout.read().decode('utf-8')
    print(res4)
    time.sleep(1800)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res5 = stdout.read().decode('utf-8')
    print(res5)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res6 = stdout.read().decode('utf-8')
    print(res6)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res7 = stdout.read().decode('utf-8')
    print(res7)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res8 = stdout.read().decode('utf-8')
    print(res8)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res9 = stdout.read().decode('utf-8')
    print(res9)
    time.sleep(180)
    stdin, stdout, stderr = ssh.exec_command(env + c2)
    res10 = stdout.read().decode('utf-8')
    print(res10)
    time.sleep(180)




#-----------------------------------------------metarecycle.py----
#**********反复接管恢复，s-s下开始******************
#---------------------------------------------------
if __name__ == '__main__':
    tr_count = 0
    Pool = "Pool-1"

    while True:
        metarecycle(ip1_sp1, Pool)
        # time.sleep(1800)       #手动构造元数据回收，每次间隔时间不超过5min
        tr_count = tr_count + 1
        print(tr_count)
 


