#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/4/22
# @Author：xiajunbo
# 该文件用于检查crash死机、以及call trace堆栈

from main import conn as con


# 查询crash
def find_Crash(ip):
    # cmd1是关过滤 ；cmd2是开过滤
    cmd1 = "ls /var/crash/ -l | grep '127.0.0.1'"
    cmd2 = "ll /var/crash/crash"
    print('Start check crash：')
    for i in range(0, len(ip)):
        con.connect_device(ip[i])
        print("【%s】" % ip[i])
        # 不知道为啥这里死活没有结果
        print(con.cmdReturn(cmd1), end=' ')
        print(con.cmdReturn(cmd2), end=' ')
        con.disconnect_device()


# 搜堆栈
def find_trace(ip, keyWord, searchTime):
    # 需要指定哪天的
    print('Start find keyword:  [%s] in %s' % (keyWord, searchTime))
    for i in range(0, len(ip)):
        con.connect_device(ip[i])
        print("【%s】" % ip[i])
        for j in range(0, len(searchTime)):
            cmd1 = 'cat /var/log/messages | grep "%s" | grep "%s" -aiF' % (keyWord, searchTime[j])
            cmd2 = 'zcat /var/log/messages.* | grep "%s" | grep "%s" -aiF' % (keyWord, searchTime[j])
            print(con.cmdReturn(cmd1), end=' ')
            print(con.cmdReturn(cmd2), end=' ')
        print()
        con.disconnect_device()


# 检查msg是否被冲掉
def lastMsg_query(ip):
    # 检查最后一个msg的时间
    cmd1 = "ls /var/log/ -l | grep 'messages.20'"
    print('Start find the last message :')
    for i in range(0, len(ip)):
        con.connect_device(ip[i])
        print("【%s】" % ip[i] + con.cmdReturn(cmd1),end=' ')
        con.disconnect_device()


if __name__ == '__main__':
    # 请修改此处
    dev_list = ['172.26.90.51', '172.26.90.52', '172.26.90.53', '172.26.90.54']
    search_time = ['Jan 7', 'Jan 8']

    lastMsg_query(dev_list)
    find_Crash(dev_list)
    # find_trace(dev_list,  "Call Trace", search_time)


