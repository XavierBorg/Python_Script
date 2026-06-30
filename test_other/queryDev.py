#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/9/3
# @Author：xiajunbo

import re, time
from main import conn as con, Vari as v, function as func


# 前端

# 服务器
# 	1. 系统| 前端插卡型号 | inititor 类型和个数 | 直连or交换机
# 	2. Vdbench：多路径版本| 流量模型 | iops  | 带宽 | 平局延时 | 最大延时 | 跌0时长
# 存储
# 	1. 设备型号 | CPU型号和个数  内存大小| OS内存大小
# 	2. 前端：Target类型和个数
# 	3. 后端:   组网方式直连or交换机| 控制器出几个口 | xan模式| 卡的型号
# 软件
# 	1. Pool | RAID | LUN
# 	2. 高级业务
# 	3. 性能统计（RAID、延时、iops、cpu使用率）
# 操作
# 	1. 自动化

# 硬件信息：cpu型号 | 内存条个数厂商 | 插卡类型|
# 服务器：系统 cpu型号| 内存条个数厂商| 插卡类型 | 多路径版本 |
# 实时统计 top使用率 、 free内存使用 、
# 解压缩失败may be realloced or wrote
def getDevInfo(ip):
    cmd1 = 'dmidecode -t memory | grep size'  # 内存大小
    cmd2 = 'dmidecode -t memory | grep Manufacturer'  # 内存条厂商
    cmd3 = 'cat slot_type_bus.txt'  # 插卡型号
    cmd4 = 'lscpu | grep \'Model name\''  # cpu型号
    cmd5 = ''  # 线缆厂商
    cmd6 = 'free -g'
    for i in range(0, len(ip)):
        con.connect_device(ip[i])
        print("【%s】" % ip[i])
        print(con.cmdReturn(cmd6), end=' ')


if __name__ == '__main__':
    dev_list = ['172.25.241.61', '172.25.241.62', '172.25.241.63', '172.25.241.64', '172.25.253.71', '172.25.253.72',
                '172.25.253.73', '172.25.253.74']
    getDevInfo(dev_list)


'''
 rm /var/crash/backup* -f  --删除文件
 '''
