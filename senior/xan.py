#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo

'''#huangxichao-0814
#ifdown-up XAN 链路
def down_xan(interface):
    cmd = 'ifdown %s' % interface
    try:
        ssh_exec_timeout(cmd, 10)
    except socket.error:
        pass

def up_xan(interface):
    cmd = 'ifup %s' % interface
    try:
        ssh_exec_timeout(cmd, 10)
    except socket.error:
        pass

def status_ifconfig_eth(eth_name):
    cmd = 'ifconfig %s |grep -i multicast -C 2'% eth_name
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    print res'''


if __name__ == '__main__':
    print()