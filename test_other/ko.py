#!/usr/bin/python3
# -*- coding: utf-8 -*-
# 可适用替换ko和so文件，先删除文件替换文件再自动重启

import re
import time

from main import conn as con
from main import  Vari as v
from pop import HA as ha


# 替换文件,并校验MD5值
def replace_ko(local,remote,ip,exp_MD5):
    print("%s 将替换到 %s：" % (local, remote))
    for i in range(0, len(ip)):
        # 只计算一次原文件的md5值，并把原文件拷贝到/mnt/xjb/目录下
        if i == 0:
            # 校验设备上之前文件的MD5值
            beforeMD5 = md5sum(ip[i],remote)
            # 把原文件拷贝到/mnt/xjb/目录下
            cp(ip,remote)
            # 删除原文件
            remove(ip[i], remote)
            # 将PC本地文件上传到设备
            sftp = con.ssh.open_sftp()
            sftp.put(local, remote)
            time.sleep(5)
            # sync命令保证替换成功
            sync(ip)
            # 校验替换后文件的MD5值
            afterMD5 = md5sum(ip[i],remote)
            print("【%s】" % ip[i], end=' ')
            # 校验前后的MD5值
            if re.search(exp_MD5, afterMD5) is None:
                print("--->NO pass!!!")
            else:
                print("---->pass!")
            print("原文件MD5值：%s" % beforeMD5 + "新文件MD5值：%s" % afterMD5, end='')
        else:
            remove(ip[i], remote)
            sftp = con.ssh.open_sftp()
            sftp.put(local, remote)
            time.sleep(5)
            sync(ip)
            afterMD5 = md5sum(ip[i],remote)
            print("【%s】" % ip[i], end=' ')
            print("新文件MD5值：%s" % afterMD5, end='')
            # print("【%s】  ---替换成功" % ip[i], end=' ')
        con.disconnect_device()
    print()


# 校验md5值
def md5sum(ip,path):
    con.connect_device(ip)
    cmd1 = "md5sum  %s " % path
    res = con.cmdReturn(cmd1)
    return res


# 删除文件
def remove(ip,path):
    con.connect_device(ip)
    cmd1 = "rm %s | y " % path
    res = con.cmdReturn(cmd1)
    return res

# cp命令
def cp(ip,src):
    con.connect_device(ip)
    # 检查并创建目标目录
    dst = "/mnt/xjb/"
    cmd_mkdir = 'mkdir -p %s' % dst
    con.cmdReturn(cmd_mkdir)

    cmd1 = 'cp %s %s' %(src,dst)
    res = con.cmdReturn(cmd1)
    return res

# 新建文件
def newfile(ip,filename):
    con.connect_device(ip)
    cmd1 = 'touch %s' % filename
    res = con.cmdReturn(cmd1)
    return res

# sync同步命令
def sync(ip):
    con.connect_device(ip)
    cmd1 = 'sync'
    res = con.cmdReturn(cmd1)
    return res


if __name__ == '__main__':
    # 设备IP
    dev_list = ['172.25.251.21','172.25.251.22','172.25.251.23','172.25.251.24']
    dev_list_1 = ['172.25.251.21','172.25.251.22','172.25.251.23','172.25.251.24','172.25.251.25','172.25.251.26','172.25.251.27','172.25.251.28']

    # 本地文件名称和路径
    local_path = 'D:\\桌面\\Replace\\cache.ko'
    file_ko = ['snapshot.ko','tpworker.ko']
    file_so = ['libsnapshot.so']
    exp_md5 = ['77dedb7a9de8a7760ebdd633d7397765']

    # 目标设备路径
    remote_koPath = "/odsp/modules/running/"
    remote_soPath = "/odsp/lib/running/"
    remote_path = '/root/'




    # 执行命令
    replace_ko(local_path, remote_path, dev_list_double, exp_md5)
    replace_ko(local_path1, remote_path1, dev_list_double, exp_md51)
    # replace_ko(local_path2, remote_path2, dev_list1, exp_md52)
    # # replace_ko(local_path3, remote_path3, dev_list, exp_md53)
    # # replace_ko(local_path4, remote_path4, dev_list, exp_md54)
    # # replace_ko(local_path5, remote_path5, dev_list, exp_md55)
    # replace_ko(local_path6, remote_path6, dev_list1, exp_md56)
    # replace_ko(local_path7, remote_path7, dev_list1, exp_md57)

    # 替换备份msg脚本 copy-msg
    # local_path10= 'D:\\桌面\\Replace\\copy-msg.sh'
    # remote_path10 = '/root/copy-msg.sh'
    # exp_md5_p = 'dbabd3f48def212d2433e7be0d08ba13'
    # for i in range(0, len(dev_list2)):
    #     newfile(dev_list[i],'copy-msg.sh')
    # replace_ko(local_path10, remote_path10, dev_list2, exp_md5_p)

    # 重启控制器
    # ha.reboot_all(v.q1_ip[1])
    # ha.reboot_all(v.q2_ip[1])

    # remote_path = '/odsp/lib/running/libclone.so'






