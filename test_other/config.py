#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/4/24
# @Author：xiajunbo
# 该文件用于配置一些设备环境

import re
from main import conn as con


# 设置自动备份(还未试验跑通)
# 替换copy-msg到root目录下
def import_file(local, remote, ip):
    print("%s 将添加到 %s" % (local, remote))
    cmd1 = 'ls -l /root/copy-msg.sh'
    for i in range(0, len(ip)):
        # 将本地文件上传到远程服务器
        sftp = con.ssh.open_sftp()
        sftp.put(local, remote)
        res = con.cmdReturn(cmd1)
        print("【%s】" % ip[i], end=' ')
        if re.search('No such file or directory',res) is None:
            print("--->pass." + '\n')
        else:
            print("---->NO pass!" + '\n')
        con.disconnect_device()


if __name__ == '__main__':
    # 连接的设备
    dev_list = ['172.25.241.61', '172.25.241.62', '172.25.241.63', '172.25.241.64', '172.25.253.71', '172.25.253.72',
                '172.25.253.73', '172.25.253.74']

    # 替换的目录，放在F盘
    local_path = 'F:\\Replace\\copy-msg'
    remote_path = '/root/'

    # 执行命令
    import_file(local_path, remote_path, dev_list)
