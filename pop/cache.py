#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo
import re, time
from random import random

from main import conn as con, Vari as v


# 自动判断禁用/启用cache
def cache_Shift():
    cmd = 'echo cache mgt query   | /odsp/bin/odsp-cli'  # 查全局写cache的状态
    cmd1 = 'echo yes |/odsp/bin/odsp-cli -e "cache mgt  modify -w  enable"'  # 启用全局写cache
    cmd2 = 'echo yes |/odsp/bin/odsp-cli -e "cache mgt  modify -w  disable"'  # 禁用全局写cache

    pattern = r"Global Write-Cache Status:(.+)"  # 需要匹配的内容
    match = re.search(pattern, con.cmdReturn(cmd))
    cache_status = match.group(1).strip()
    # print '当前cache状态是：%s' % cache_status

    if cache_status == 'Enabled':
        print(con.cmdResult(cmd2) + "disable cache  " + v.date(), end=' ')
    else:
        print(con.cmdResult(cmd1) + "enable cache  " + v.date(), end=' ')
    time.sleep(5)


# 修改lun写缓存 状态
def modify_wcache_status(lun, status):
    cmd = 'echo lun writecache modify -n %s -w %s| /odsp/bin/odsp-cli' % (lun, status)
    print(con.cmdResult(cmd) + "%s write cache modify :  %s  " % (lun, status)+ v.date(), end='')


# 修改LUN写缓存 分配策略
def modify_wcache_allocMode(*args):
    if args[1] == "fixed" :
        cmd = 'echo lun writecache modify -n %s -a %s -p %s | /odsp/bin/odsp-cli' % (args[0],args[1],args[2])
        print(con.cmdResult(cmd) + "%s lun write cache modify allocMode:  %s  %s " % (args[0], args[1],args[2]) + v.date(), end='')
    elif args[1] == "dynamic":
        cmd = 'echo lun writecache modify -n %s -a %s  | /odsp/bin/odsp-cli' % (args[0],args[1])
        print(con.cmdResult(cmd) + "%s write cache modify allocMode:  %s  " % (args[0],args[1]) + v.date(), end='')


# 修改cache水位线为随机值
def modify_cache_watermark_random():
    high_w = random.choice(range(60,91))
    low_w = random.choice(range(30,51))
    stripe_w = random.choice(range(1,101))
    aging_time = random.choice(range(1,31))
    idle_time = random.choice(range(1,11))
    cmd = 'echo cache flush modify -H %s -l %s -s %s -a %s -t %s | /odsp/bin/odsp-cli' % (high_w,low_w,stripe_w,aging_time,idle_time)
    print(con.cmdResult(cmd) + "H=%s;l=%s;s=%s;a=%s;i=%s"% (high_w,low_w,stripe_w,aging_time,idle_time) + v.date(), end=' ')


# 修改lun读缓存 状态
def modify_rcache_status(lun, status):
    cmd = 'echo lun readcache modify -n %s -r %s| /odsp/bin/odsp-cli' % (lun, status)
    print(con.cmdResult(cmd) + "%s read cache modify :  %s  " % (lun, status)+ v.date(), end='')


# 修改LUN读缓存 分配策略
def modify_rcache_allocMode(*args):
    if args[1] == "fixed" :
        cmd = 'echo lun readcache modify -n %s -a %s -p %s | /odsp/bin/odsp-cli' % (args[0],args[1],args[2])
        print(con.cmdResult(cmd) + "%s read cache modify allocMode:  %s  %s " % (args[0], args[1],args[2]) + v.date(), end='')
    elif args[1] == "dynamic":
        cmd = 'echo lun readcache modify -n %s -a %s  | /odsp/bin/odsp-cli' % (args[0],args[1])
        print(con.cmdResult(cmd) + "%s  read cache modify allocMode:  %s  " % (args[0],args[1]) + v.date(), end='')


# 修改LUN读缓存 预读策略
def modify_rcache_prefetch(*args):
    if args[1] == "fixed" or args[1] == "dynamic" :
        cmd = 'echo lun readcache modify -n %s -m %s -d %s | /odsp/bin/odsp-cli' % (args[0],args[1],args[2])
        print(con.cmdResult(cmd) + "%s read cache modify prefetch:  %s  %s " % (args[0], args[1],args[2]) + v.date(), end='')
    elif args[1] == "off":
        cmd = 'echo lun readcache modify -n %s -m %s  | /odsp/bin/odsp-cli' % (args[0],args[1])
        print(con.cmdResult(cmd) + "%s  read cache modify prefetch:  %s  " % (args[0],args[1]) + v.date(), end='')


# 查询冻结缓存
def get_frozen():
    cmd = 'echo lun writecache getfwc |/odsp/bin/odsp-cli'
    print(con.cmdResult(cmd) + "write cache getfwc:  " + v.date(), end='')


# 删除冻结缓存
def delete_frozen(lun):
    cmd = "echo lun writecache deletefwc -l %s |/odsp/bin/odsp-cli " % lun
    print(con.cmdResult(cmd) + "%s  writecache deletefwc" % lun + v.date(), end='')




if __name__ == '__main__':
    # con.connect_device(v.q1_ip[1])
    # modify_rcache_allocMode("A","fixed",70)
    # modify_rcache_prefetch("A","off")
    # get_frozen()
    count = 0
    while True:
        print(count)
        count = count + 1
        con.connect_device(v.q1_ip[1])
        cache_Shift()
        time.sleep(600)