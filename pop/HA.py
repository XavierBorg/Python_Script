#!/usr/bin/python3
# -*- coding: utf-8 -*-
import re, time, socket
from main import conn as con, Vari as v


# 重启单个SP
def reboot(con_sp, op_sp):
    con.connect_device(con_sp)
    cmd = 'echo yes |/odsp/bin/odsp-cli -e "system mgt reboot -s %s"' % op_sp
    print(con.cmdResult(cmd) + "reboot %s " % op_sp + v.date(), end='')


# 重启所有sp
def reboot_all(con_sp):
    con.connect_device(con_sp)
    cmd = 'echo yes |/odsp/bin/odsp-cli -e "system mgt reboot -s all"'
    print(con.cmdResult(cmd) + "reboot all sp " + v.date(), end='')


# HWM下电
def hwmDown(con_sp, op_sp):
    con.connect_device(con_sp)
    cmd = 'HWManager -t -pwrctl -%s -foff' % op_sp
    con.cmdReturn(cmd)
    print('【success】' + "hwmdowm %s " % op_sp + v.date(), end='')


# rsmd 对端
def rsmd_peer(con_sp):
    con.connect_device(con_sp)
    cmd = 'HWManager -t -oppwrctl  -rsmd'
    con.cmdReturn(cmd)
    print('【success】' + "%s rsmd peer "% con_sp+ v.date(), end='')


# 死机本端
def dead(ip):
    con.connect_device(ip)
    print("【%s】 echo c > /proc/sysrq-trigger" % ip + v.date(), end='')
    cmd = 'echo c > /proc/sysrq-trigger'
    # 如果调用公共模块来执行命令，每次死机完不会执行到下一个命令，可能是res = stdout.read()获取不到结果导致，修改后去掉改行代码
    try:
        con.ssh.exec_command(v.env + cmd, 2)
        con.logger.info(cmd)
    except socket.error:
        pass


# NT闪断
def nt_dowm(con_sp, mode):
    con.connect_device(con_sp)
    if mode == "sp1_sp2":
        cmd = 'echo 12 >/proc/nt/endis_nt'
    elif mode == "sp1_sp3":
        cmd = 'echo 13 >/proc/nt/endis_nt'
    elif mode == "sp1_sp4":
        cmd = 'echo 14 >/proc/nt/endis_nt'
    elif mode == "sp2_sp3":
        cmd = 'echo 13 >/proc/nt/endis_nt'
    elif mode == "sp2_sp4":
        cmd = 'echo 14 >/proc/nt/endis_nt'
    elif mode == "sp3_sp4":
        cmd = 'echo 14 >/proc/nt/endis_nt'
    else:
        print("input error")
    print(con.cmdResult(cmd) + "reboot all sp " + v.date(), end='')


# 单次HA接管
def takeover(con_sp, op_sp):
    con.connect_device(con_sp)
    cmd = 'echo ha mgt takeover -t %s| /odsp/bin/odsp-cli' % op_sp
    print(con.cmdResult(cmd) + "%s ha takecover  " % op_sp + v.date(), end='')


# 单次HA恢复
def ha_recover(con_sp, op_sp):
    con.connect_device(con_sp)
    cmd = 'echo ha mgt recover -i %s| /odsp/bin/odsp-cli' % op_sp
    print(con.cmdResult(cmd) + "%s ha recover  " % op_sp + v.date(), end='')


#  NT闪断
def ntDown(local, remote, exp_ha):
    con.connect_device(local)
    # 双控/四控G2构造NT闪断：echo 12 > /proc/nt/endis_nt'
    # 四控G3博通 构造NT闪断： echo "dcport1 disable" > /sys/class/bnxt_en/link
    # 四控G3 E810 构造NT闪断：echo "dcport1 disable" > /sys/class/ice/link
    cmd1 = 'echo "dcport1 disable" > /sys/class/bnxt_en/link'
    # cmd1 = 'echo "dcport1 disable" > /sys/class/ice/link'
    print(con.cmdReturn(cmd1) + "%s NT Down1  " % local + v.date(), end='')
    time.sleep(4)
    cmd2 = 'echo "dcport1 enable" > /sys/class/bnxt_en/link'
    # cmd2 = 'echo "dcport1 enable" > /sys/class/ice/link'
    print(con.cmdReturn(cmd2) + "%s NT Down2  " % local + v.date(), end='')
    time.sleep(2400)
    ha_check(remote, exp_ha)


# 启用HA自动恢复开关
def en_autoRecover(con_sp):
    con.connect_device(con_sp)
    cmd = 'echo ha mgt modify -a enable | /odsp/bin/odsp-cli'
    print(con.cmdResult(cmd) + "enable ha auto recover  " + v.date(), end='')


# 禁用HA自动恢复开关
def dis_autoRecover(con_sp):
    con.connect_device(con_sp)
    cmd = 'echo ha mgt modify -a disable | /odsp/bin/odsp-cli'
    print(con.cmdResult(cmd) + "disable ha auto recover  " + v.date(), end='')


# 检查ha状态直到预期的HA
def ha_check(con_sp, exp_ha):
    con.connect_device(con_sp)
    # 1min查询一次HA，直到查到预期HA
    while True:
        res = get_ha(con_sp)
        if re.search(exp_ha, res) is None:
            time.sleep(60)
            continue
        else:
            break


# 查询HA状态
def get_ha(con_sp):
    con.connect_device(con_sp)
    cmd1 = 'echo ha mgt getstatus | /odsp/bin/odsp-cli'
    stdin, stdout, stderr = con.ssh.exec_command(v.env + cmd1, 2)
    res = '\n' + stdout.read().decode('utf-8') + '\n'
    con.logger.info(res)  # 仅记录log

    # 捕获获取失败的情况
    if re.search(v.cmd_ok, res) is None:
        return "Failed get_ha ！"
    else:
        return res

