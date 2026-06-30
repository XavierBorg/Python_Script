#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re, time, socket
from main import conn as con, Vari as v
from pop import HA as ha
from pop import disk


# 重启+HWM下电+死机
def reboot_dead_HWM(haCheak_sp, exp_ha):
    count = 0
    while True:
        count = count + 1
        print(count)
        op_sp_reboot = ['SP2','SP3']
        op_sp_hwm = ['sp2','sp3']
        for i in op_sp_reboot:
            ha.reboot(haCheak_sp, i)  # 重启
            time.sleep(180)
        time.sleep(1800)
        ha.ha_check(haCheak_sp, exp_ha)

        for i in op_sp_hwm:
            ha.hwmDown(haCheak_sp, i)  # 下电
            time.sleep(180)  # 四控最好不要同时下电，可能出现不能自动开机
        time.sleep(1800)
        ha.ha_check(haCheak_sp, exp_ha)

        ha.dead(v.q1_ip[2])  # 死机
        time.sleep(1800)
        # ha.dead(v.q1_ip[1])
        # time.sleep(1800)
        ha.ha_check(haCheak_sp, exp_ha)
        time.sleep(180)


# 重启/HWM下电/死机三端
def reboot_dead_HWM_Tree(haCheak_sp, exp_ha):
    # reboot_dead_HWM(v.d1_ip[1],v.s_s) # 重启/死机/下电交替
    op_sp = ['SP2', 'SP3', 'SP4']
    dead_op_sp = ['172.26.90.52', '172.26.90.53', '172.26.90.54']
    count = 0
    while True:
        count = count + 1
        print(count)
        reboot_more(v.q1_ip[1], op_sp, v.s_s_s_s, 1)  # 反复重启
        hwmDown_more(v.q1_ip[1], op_sp, v.s_s_s_s, 1)  # 反复下电
        dead_more(v.q1_ip[1], dead_op_sp, v.s_s_s_s, 3) # 反复死机
        time.sleep(300)


# 下电一端/两端/三端
def hwm_single_double_tree(haCheak_sp, exp_ha):
    # reboot_dead_HWM(v.d1_ip[1],v.s_s) # 重启/死机/下电交替
    op_sp_1 = ['sp2']
    op_sp_2 = ['sp3', 'sp4']
    op_sp_3 = ['sp2', 'sp3', 'sp4']
    count = 0
    while True:
        count = count + 1
        print(count)
        hwmDown_more(v.q1_ip[1], op_sp_1, v.s_s_s_s, 1)
        hwmDown_more(v.q1_ip[1], op_sp_2, v.s_s_s_s, 1)
        hwmDown_more(v.q1_ip[1], op_sp_3, v.s_s_s_s, 1)
        time.sleep(300)


# -----------------------------------------------------------------------
# 多个重启
def reboot_more(con_sp, op_sp, exp_ha, work_mode):
    con.connect_device(con_sp)
    # work_mode：1 同时重启  2 交替重启，恢复到s-s 3 交替重启，不恢复到s-s
    if work_mode == 1:
        for i in op_sp:
            cmd = 'echo yes |/odsp/bin/odsp-cli -e "system mgt reboot -s %s"' % (i)
            print(con.cmdResult(cmd) + "reboot %s " % i + v.date(), end=' ')
        time.sleep(1800)
        ha.ha_check(con_sp, exp_ha)
    elif work_mode == 2:
        for i in op_sp:
            cmd = 'echo yes |/odsp/bin/odsp-cli -e "system mgt reboot -s %s"' % (i)
            print(con.cmdResult(cmd) + "reboot %s " % i + v.date(), end=' ')
            time.sleep(3600)
            ha.ha_check(con_sp, exp_ha)
    elif work_mode == 3:
        for i in op_sp:
            cmd = 'echo yes |/odsp/bin/odsp-cli -e "system mgt reboot -s %s"' % (i)
            print(con.cmdResult(cmd) + "reboot %s " % i + v.date(), end=' ')
            # 5min重启一个控制器，不需要等到s-s-s-s
            time.sleep(300)
        time.sleep(3600)
        ha.ha_check(con_sp, exp_ha)
    else:
        return


# 多个HWM下电(1同时，2交替，3交替不查HA)
def hwmDown_more(con_sp, op_sp, exp_ha, work_mode):
    con.connect_device(con_sp)
    if work_mode == 1:
        for i in op_sp:
            cmd = 'HWManager -t -pwrctl -%s -foff' % (i)
            con.cmdReturn(cmd)
            print('【success】' + "hwmdowm %s " % (i) + v.date(), end=' ')
            # # 同时下电多个控制器，四控有可能出现前面的控制器不会自动开机，一直以来存在的缺陷，所以这里需要延迟下命令之间的时间（这里就相当于依次下电了）
            #             # time.sleep(120)
        time.sleep(1800)
        ha.ha_check(con_sp, exp_ha)
    elif work_mode == 2:
        for i in op_sp:
            cmd = 'HWManager -t -pwrctl -%s -foff' % (i)
            con.cmdReturn(cmd)
            print('【success】' + "hwmdowm %s " % (i) + v.date(), end='')
            time.sleep(3600)
            ha.ha_check(con_sp, exp_ha)
    elif work_mode == 3:
        for i in op_sp:
            cmd = 'HWManager -t -pwrctl -%s -foff' % (i)
            print(con.cmdReturn(cmd) + "hwmdowm %s " % (i) + v.date(), end='')
            time.sleep(300)
        time.sleep(3600)
        ha.ha_check(con_sp, exp_ha)
    else:
        return


# 多个接管
def takeover_more(con_sp, op_sp, exp_ha, work_mode):
    con.connect_device(con_sp)
    # work_mode：1 同时接管  2 交替接管，恢复到s-s 3 交替接管，不恢复到s-s
    if work_mode == 1:
        ha.dis_autoRecover(con_sp)
        for i in op_sp:
            ha.takeover(con_sp, i)
        time.sleep(900)
        ha.en_autoRecover(con_sp)
        ha.ha_check(con_sp, exp_ha)
        time.sleep(300)
    # 2、交替接管，恢复到s-s
    elif work_mode == 2:
        for i in op_sp:
            ha.dis_autoRecover(con_sp)
            ha.takeover(con_sp, i)
            time.sleep(3600)
            ha.ha_check(con_sp, exp_ha)
    # 3、交替接管，不恢复到s-s
    elif work_mode == 3:
        for i in op_sp:
            ha.takeover(con_sp, op_sp)
            time.sleep(300)
        time.sleep(3600)
        ha.ha_check(con_sp, exp_ha)
    else:
        return


# 多个死机
def dead_more(con_sp, op_sp, exp_ha, work_mode):
    # con_sp用于最后用于连接sp校验ha,op_sp用于连接要死机的ip
    # 1、同时死机
    if work_mode == 1:
        ha.dead(op_sp)
        time.sleep(1800)
        ha.ha_check(con_sp, exp_ha)
    # 2、交替死机,恢复s-s-s-s
    elif work_mode == 2:
        for i in range(0, len(op_sp)):
            ha.dead(op_sp[i])
            time.sleep(300)
            ha.ha_check(con_sp, exp_ha)
    # 3、交替死机，不恢复s-s-s-s
    elif work_mode == 3:
        for i in range(0, len(op_sp)):
            ha.dead(op_sp[i])
            time.sleep(120)
        time.sleep(1800)
        ha.ha_check(con_sp, exp_ha)
    else:
        return


# 交替rsmd重启对端fsu
def rsmd_fsuopp(fp1,fp2):
    ha.rsmd_peer(fp1)
    time.sleep(600)
    ha.ha_check(fp2, v.p_d)
    ha.rsmd_peer(fp2)
    time.sleep(600)
    ha.ha_check(fp1, v.d_p)


if __name__ == '__main__':
    # hwm_single_double_tree(v.q1_ip[1],v.s_s_s_s)
    # reboot_dead_HWM_Tree(v.q1_ip[1],v.s_s_s_s)
    # reboot_dead_HWM(v.q1_ip[1],v.s_s_s_s) # 重启/死机/下电交替
    # reboot_dead_HWM(v.q1_ip[1], v.s_s_s_s)
    op1=['SP2','SP3']
    op2 = ['SP1', 'SP4']
    count = 0
    while True:
        count = count + 1
        print(count)
        # reboot_more(v.q1_ip[1],op1,v.s_s_s_s,1)
        # reboot_more(v.q1_ip[2],op2, v.s_s_s_s, 1)
        # time.sleep(3600)
        ha.ntDown(v.q1_ip[1],v.q1_ip[4],v.s_s_s_s)
    #     # rsmd_fsuopp(v.fsu1_ip[1],v.fsu1_ip[2]) # 反复rsmd重启对端
    #     # rsmd_fsuopp(v.fsu2_ip[1], v.fsu2_ip[2])
    #     reboot_dead_HWM(v.q1_ip[1],v.s_s_s_s)
        # ha.ntDown(v.q1_ip[1],v.q1_ip[2],v.s_s_s_s)
        # dead_more(v.q1_ip[1],v.q1_ip[2],v.s_s_s_s,1) # 反复死机
        # disk.remove(disk_list)
        # time.sleep(600)
        # disk.add(disk_list)
        # disk.remove(disk_list)
        # time.sleep(600)
        # disk.add(disk_list)

        # takeover_more(v.q1_ip[1],op_sp,v.s_s_s_s,1)
        # hwmDown_more(v.d1_ip[1], op_sp, v.s_s, 1)  # 反复下电
        # time.sleep(1800)