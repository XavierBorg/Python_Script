#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo
import time

from main import conn as con, Vari as v, function as func


# Reset DSU
def reset_dsu(dsu):
    cmd = ('echo update mgt resetdsu -d %s -f fp2 | /odsp/bin/odsp-cli' % dsu)
    print(con.cmdResult(cmd) + "resetdsu %s  " % dsu + v.date(), end=' ')

def reset_dsu1(dsu):
    cmd = ('echo update mgt resetdsu -d %s -f fp1 | /odsp/bin/odsp-cli' % dsu)
    print(con.cmdResult(cmd) + "resetdsu %s  " % dsu + v.date(), end=' ')


# 查询电池信息
def query_bat_info():
    cmd = 'HWManager -g -batinfo'
    print(con.cmdReturn(cmd) + v.date(), end=' ')


# 下电网口
def if_dowm(ethernet_port):
    cmd = 'ifdown %s' % ethernet_port
    con.cmdReturn(cmd)
    print('【success】' + "ifdown %s " % ethernet_port + v.date(), end='')


# 上电网口
def if_up(ethernet_port):
    cmd = 'ifup %s' % ethernet_port
    con.cmdReturn(cmd)
    print('【success】' + "ifup %s " % ethernet_port + v.date(), end='')


# 上电IO插卡
def up_ioCard(ip, slot):
    con.connect_device(ip)
    print("【%s】" % ip, end=' ')
    for i in range(0, len(slot)):
        cmd = '/home/driver/hotplug/slot_hp_ctrl_test %s on' % slot[i]
        print("Up ioCard-%s  " % slot[i] + v.date(), end=' ')
        print(con.cmdReturn(cmd), end=' ')
    con.disconnect_device()


# 下电IO插卡
def down_ioCard(ip, slot):
    con.connect_device(ip)
    print("【%s】" % ip, end=' ')
    for i in range(0, len(slot)):
        cmd = '/home/driver/hotplug/slot_hp_ctrl_test %s off' % slot[i]
        print("Down ioCard-%s  " % slot[i] + v.date(), end=' ')
        print(con.cmdReturn(cmd), end=' ')
    con.disconnect_device()


'''
上电FC卡：cmd = 'echo 1 >/sys/bus/pci/slots/%s/power'%slot_id
下电FC卡：cmd = 'echo 0 >/sys/bus/pci/slots/%s/power'%slot_id
上电SAS卡：cmd = 'echo 1 >/sys/bus/pci/slots/%s/power'%slot_id
下电SAS卡:cmd = 'echo 0 >/sys/bus/pci/slots/%s/power'%slot_id
'''
'''
#查询卡的状态
def query_io_card_status(slot_id):
	print "STEP : query_io_card_status  time is @@@@@@   " + time.strftime('%Y%m%d--%H:%M:%S')
	cmd = 'cat /sys/bus/pci/slots/%s/power'%slot_id
	stdin,stdout,stderr = ssh.exec_command(env + cmd)
	res = stdout.read()
	print "now the status of the slot %s is :%s"%(slot_id,res)

	#ifup网口
def ifup_eth(eth_name):
    cmd = 'ifup %s' % eth_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    print '    ifup eth:%s ' % eth_name  


#ifdown网口
def ifdown_eth(eth_name):
    cmd = 'ifdown %s' % eth_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    print '    ifdown eth:%s ' % eth_name 

def ifconfig_eth(eth_name):
    cmd = 'ifconfig %s |grep -i running -C 2'% eth_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    print res
'''


# FSU双卡模式，下电上电网口
def updowm_ethPort():
    for i in range(1, 5):  # SP
        con.connect_device(v.q1_ip[i])
        for j in range(1, 5):  # 网口
            eth_3 = "eth_%s_3_%s" % (i, j)
            eth_6 = "eth_%s_6_%s" % (i, j)
            if_dowm(eth_3)
            time.sleep(5)
            # x_6_1默认配置好的，不需要配置.如果下电会导致连不到带B的FSU，RAID故障。需要重新下电机头/FSU，再上电FSU/机头
            if eth_6 != "eth_%s_6_1" % i:
                if_dowm(eth_6)
                time.sleep(5)
            else:
                time.sleep(5)

    for i in range(1, 5):  # SP
        con.connect_device(v.q1_ip[i])
        for j in range(1, 5):  # 网口
            eth_3 = "eth_%s_3_%s" % (i, j)
            eth_6 = "eth_%s_6_%s" % (i, j)
            if_up(eth_3)
            time.sleep(5)
            if eth_6 != "eth_%s_6_1" % i:  # x_6_1默认配置好的，不需要配置
                if_up(eth_6)
                time.sleep(5)
            else:
                time.sleep(5)
    print()


if __name__ == '__main__':
    # updowm_ethPort() # 上下电网口
    con.connect_device(v.q1_ip[1])
    fp_list = "101:0:1"
    count = 0
    while True:
        count = count + 1
        print(count)
        reset_dsu(fp_list)
        time.sleep(1200)
        reset_dsu1(fp_list)
        time.sleep(1200)

