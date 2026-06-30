#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2025/3/31
# @Author：xiajunbo

import re, time
from main import conn as con, Vari as v, function as func
from pop import lun
from test_project import rowSnap


if __name__ == '__main__':
    count = 1
    while True:
        print(count)
        con.connect_device(v.d2_ip[1])
        rowSnap.rebuild('CG-0001-R2-250409184832')
        time.sleep(60)
        rowSnap.rebuild('CG-0001-R2-250408110844','CG-0001-R2-250409184832')
        time.sleep(60)
        rowSnap.rebuild('CG-0001-R2-250408110838','CG-0001-R2-250409184832')
        time.sleep(1800)
        count = count + 1

# if __name__ == '__main__':
#     count = 5
#     sourse_group = "CG-0001"
#     while True:
#         print(count)
#         snap_group = "CG-R1-snap%s" % count
#         snap_group2 = "CG-R2-snap%s" % count
#
#         t = count-1
#         snap_group_before = "CG-R1-snap%s" % t
#         snap_group2_before = "CG-R2-snap%s" % t
#
#         # 删除上一个2级快照、1级快照(如果启用了克隆不允许删除)
#         con.connect_device(v.d1_ip[1])
#         rowSnap.delete_row(snap_group2_before)
#         time.sleep(60)
#         rowSnap.delete_row(snap_group_before)
#         time.sleep(60)
#         con.disconnect_device()
#
#         # 创建1级和2级快照
#         con.connect_server(v.server_IP[1])
#         # con.cmdReturn('cd /root/spd_script/')
#         con.cmdReturn('sh /root/spd_script/create_snap.sh %s %s' %(sourse_group,snap_group))
#         time.sleep(60)
#         con.cmdReturn('sh /root/spd_script/create_snap.sh %s %s' %(snap_group,snap_group2))
#         time.sleep(60)
#         con.disconnect_device()
#
#         # 1级快照启用克隆
#         con.connect_device(v.d1_ip[1])
#         lunlist = lun.GroupNember_query(snap_group)
#         con.disconnect_device()
#
#         for i in lunlist:
#             cloneLun1 = "Clone-%s-1" % i
#             cloneLun2 = "Clone-%s-2" % i
#             con.connect_server(v.server_IP[1])
#             con.cmdReturn('sh /root/spd_script/enable_clone.sh %s %s' %(i,cloneLun1))    # 启用克隆1
#             time.sleep(60)
#             con.cmdReturn('sh /root/spd_script/enable_clone.sh %s %s' % (i, cloneLun2))  # 启用克隆2
#             time.sleep(60)
#             # 关联克隆LUN 2
#             # con.cmdReturn('sh /root/spd_script/mapping.sh LUN-Group-1 %s' % (cloneLun2))
#             con.disconnect_device()
#
#         time.sleep(7200)  # 等待2h克隆完成
#         # 删除克隆目标LUN
#         con.connect_device(v.d1_ip[1])
#         for i in lunlist:
#             cloneLun1 = "Clone-%s-1" % i
#             cloneLun2 = "Clone-%s-2" % i
#             lun.delete_lun(cloneLun1)
#             lun.delete_lun(cloneLun2)
#         con.disconnect_device()
#
#         count = count + 1
#         print()
