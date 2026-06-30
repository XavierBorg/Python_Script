#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re, time
from main import conn as con, Vari as v, function as func
from test_other import server as ser
from senior import clone
from senior import snapshot
from pop import HA


# 批量启用克隆
def enable():
    con.connect_device(v.q1_ip[1])
    for i in range(1, 21):
        local = "Thin-LUN-" + str(i).zfill(4)  # zfill(4)自动填充四位，不够前面补0
        remote2 = "Clone-Thin-LUN-" + str(i).zfill(4)
        his_row = "Thin-LUN-"+str(i).zfill(4)+"-R1-241120191623"
        remote1 = "Clone-Thin-LUN-" + str(i).zfill(4) + "-R1-241120191623"

        clone.enableCurrent(remote1, remote2)
        clone.enableHistory(local, remote1,his_row)  # 启用克隆，历史数据
        # copy.enableCurrent(local[i],remote[i]) # 启用克隆，当前数据


# 反复暂停、继续拷贝、开始克隆  --战绩:0/1
def pause_resume():
    con.connect_device(v.q1_ip[1])
    count = 0
    while True:
        count = count + 1
        print(count)
        for i in range(1, 41):
            remote = "Clone-R1-Thin-LUN-" + str(i).zfill(4)
            status = clone.query(remote)

            if status == 'Clone Pause': # 暂停，就继续克隆
                clone.resume(remote)
            elif status == 'Cloning': # 克隆中，就暂停克隆
                clone.pause(remote)
            elif (status == 'Cloned') | (status == 'Unclone'): # 克隆完成|未克隆，就开始正向全量克隆
                clone.startClone_ForwardFull(remote)
            else:
                print('拷贝异常')
            time.sleep(5)
        time.sleep(300)


if __name__ == '__main__':
    enable()
    # pause_resume()












# 自动创建拷贝对(没有拷贝对时)
# # 几个注意的点：1）启用拷贝时，目标LUN需要取消挂载
# def copy_auto(dev_ip, ser_ip):
#     local = ['Thin-LUN-0001','Thin-LUN-0002']
#     remote = ['Copy-Thin-LUN-0001','Copy-Thin-LUN-0002']
#     history_row = ['Thin-LUN-0001-R1-231110094002','Thin-LUN-0002-R1-231110094002']
#     md5_lun = '14 15'
#     exp_md5_1 = '754af-09017'
#     exp_md5_2 = 'df093-fb219'
#
#     count = 0
#     while True:
#         con.connect_device(dev_ip)
#         # 字符串匹配出来的是字符串，所以这里不能写数字0
#         if get_copyNum() == '0':
#             # 偶数就校验快照1 ，奇数就时间点2
#             if count == 0:
#                 print('第一次启用拷贝，不需要校验目标LUN的数据！')
#             elif count % 2 == 0:
#                 ser.md5Check(v.server_IP[2], md5_lun, exp_md5_2)
#             else:
#                 ser.md5Check(v.server_IP[2], md5_lun, exp_md5_1)
#
#             # 启用拷贝对，需要先取消挂载目标LUN
#             count = count + 1
#             print(count)
#             ser.umount(ser_ip, md5_lun)
#             con.connect_device(dev_ip)
#             if count % 2 == 0:
#                 for i in range(0, len(remote)):
#                     # 当前数据拷贝
#                     # enable_copy(local[i], remote[i])
#                     # 历史数据拷贝-ROW/Point
#                     enable_copyHistory(local[i], remote[i],2)
#                     # enable_copyHistory(local[i], remote[i], 1)
#             else:
#                 for i in range(0, len(remote)):
#                     enable_copyHistory(local[i], remote[i],history_row[i])
#             ser.mount(ser_ip, md5_lun)
#         else:
#             time.sleep(300)
#
#



