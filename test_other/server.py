#!/usr/bin/python3
# -*- coding: utf-8 -*-
import sys, re, time
from main import conn as con, Vari as v


# 扫描lun
def lun_scan():
    cmd = 'echo lun scan | mpadmin'
    stdin, stdout, stderr = con.ssh.exec_command(cmd)
    res = 'cmd: ' + cmd + '\n' + 'res: ' + stdout.read() + '\n'
    con.logger.info(res)
    # Scan lun num: 69
    # print '【' + v.date() + '】'  # 命令
    print ('lun scan successfully')  # 结果


# 挂载
def mount(ip, lun):
    con.connect_server(ip)
    lun_scan()
    con.cmdReturn('/root/mount.sh %s' % lun)
    con.disconnect_device()


# 取消挂载
def umount(ip, lun):
    con.connect_server(ip)
    con.cmdReturn('/root/umount.sh %s' % lun)
    con.disconnect_device()


# 校验MD5值
def md5Check(ip, md5_lun, exp_md5):
    # 需要重新挂载保证数据准确性
    umount(ip, md5_lun)
    mount(ip,md5_lun)
    con.connect_server(ip)
    cmd1 = "/root/md5sum.sh %s " % md5_lun
    stdin, stdout, stderr = con.ssh.exec_command(cmd1)
    res = 'cmd: ' + cmd1 + '\n' + 'res: ' + stdout.read()  # 命令+结果
    con.logger.info(res)
    time.sleep(5)

    # dm-\d+ 匹配字符串中的 "dm-" 后面跟着一组数字。
    # (\w+)  提取的部分是列表,使用括号创建了一个捕获组，匹配并捕获了一组字母、数字或下划线字符。
    pattern = r'dm-(\d+): (\w+)'
    results = re.findall(pattern, res)
    get_md5 = '-'.join(result[1] for result in results)

    print(get_md5)
    if re.search(exp_md5, get_md5):
        print('md5 数据一致')
    else:
        print('md5 数据不一致')
        exit(sys.exit())
    con.disconnect_device()


# 后台任务结合HA
# def backTask_ha():
#     print 'Start：  '+v.date()
#     while True:
#         res = find_msgLastLine()
#         if re.search(findMsg, res) != None:
#             print '>>>find find find!   ' + res
#             ha.hwmDown(v.double_ip[1], 'sp2',v.s_s)
#             time.sleep(900)
#         elif re.search(findMsg1, res) != None:
#             print '>>>find find find!  ' + res
#             ha.hwmDown(v.double_ip[1], 'sp2',v.s_s)
#             time.sleep(900)
#         else :
#             time.sleep(2)


# 获取最后一行实时诊断信息
def getMsgLast():
    cmd = 'cat /var/log/messages | tail -n 1'
    return con.cmdReturn(cmd)


if __name__ == '__main__':
    con.connect_device(v.double_ip[1])
