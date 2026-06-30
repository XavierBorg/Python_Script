#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo

import paramiko
import logging
import time
import re
import os
import socket
import sys
import random
import threading
from xml.etree import ElementTree as ET

# 脱机所有磁盘
def offline_all():
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    f = open('%s\\tmp1' % tmp_dir, 'w')
    buf = ("""list disk""")
    f.write(buf)
    f.close()

    f = open('%s\\tmp1.bat' % tmp_dir, 'w')
    f.write("""diskpart /s %s\\tmp1\n""" % tmp_dir)
    f.close()
    out = os.popen('%s\\tmp1.bat' % tmp_dir).read().decode('GBK').encode('utf-8')

    disk_list = re.findall("\s+.+\s+(\d+)\s\s+.+", out)
    for i in disk_list:
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s
        offline disk
        attributes disk clear readonly""" % i)
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')


# 联机所有的磁盘
def online_all():
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    f = open('%s\\tmp1' % tmp_dir, 'w')
    buf = ("""list disk""")
    f.write(buf)
    f.close()

    f = open('%s\\tmp1.bat' % tmp_dir, 'w')
    f.write("""diskpart /s %s\\tmp1\n""" % tmp_dir)
    f.close()
    out = os.popen('%s\\tmp1.bat' % tmp_dir).read().decode('GBK').encode('utf-8')

    disk_list = re.findall("\s+.+\s+(\d+)\s\s+.+", out)
    for i in disk_list:
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s
        attributes disk clear readonly
        online disk""" % i)
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2013-12-06
# ---Note       : disk offline.
#                客户端脱机
# ---@param[in] : disk begin id and end id
# ---@return    : None
# ----------------------------------------------
def offline_begin_end(begin, end):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    for i in range(begin, end):
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s
        offline disk
        attributes disk clear readonly
        """ % i)
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2013-12-03
# ---Note       : disk online.
#                客户端联机
# ---@param[in] : disk begin id and end id.
# ---@return    : None
# ----------------------------------------------
def online_begin_end(begin, end):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    for i in range(begin, end):
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s        
        attributes disk clear readonly
        online disk
        """ % i)
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')

    # ----------------------------------------------


# ---Author     : weisha
# ---Create     : 2014-01-14
# ---Note       : wait process.
#                获取磁盘id
# ---@param[in] : time_wait.
# ---@return    : None
# ----------------------------------------------
def get_offline_online_disk_id(volume_list):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)
    diskid = []
    for volume in volume_list:
        f = open('%s\\tmp1' % tmp_dir, 'w')
        buf = ("""select volume=%s
        detail volume
        """ % volume)
        f.write(buf)
        f.close()
        f = open('%s\\tmp1.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp1\n""" % tmp_dir)
        f.close()
        out = os.popen('%s\\tmp1.bat' % tmp_dir).read().decode('GBK').encode('utf-8')
        diskid.extend(re.findall("\s+.+\s+(\d+)\s\s+.+", out))
    return diskid


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2014-01-14
# ---Note       : offline_simple.
#                给指定id的disk脱机.
# ---@param[in] : diskid_list.
# ---@return    : None
# ----------------------------------------------
def offline_simple(diskid_list):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)
    for disk_id in diskid_list:
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s        
        attributes disk clear readonly
        offline disk
        """ % disk_id)
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2014-01-14
# ---Note       : online_simple.
#                给指定id的disk联机
# ---@param[in] : diskid_list.
# ---@return    : None
# ----------------------------------------------
def online_simple(diskid_list):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)
    for disk_id in diskid_list:
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s        
        attributes disk clear readonly
        online disk
        """ % disk_id)
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2014-01-14
# ---Note       : diskpart scan.
#                磁盘扫描
# ---@param[in] : None.
# ---@return    : None
# ----------------------------------------------
def dir_scan():
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    f = open('%s\\tmp1' % tmp_dir, 'w')
    buf = ("""rescan""")
    f.write(buf)

    f = open('%s\\tmp1.bat' % tmp_dir, 'w')
    f.write("""diskpart /s %s\\tmp1\n""" % tmp_dir)
    f.close()
    os.popen('%s\\tmp1.bat' % tmp_dir).read().decode('GBK').encode('utf-8')

    f.close()


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2014-01-14
# ---Note       : diskpart create volume.
#                建卷
# ---@param[in] : disk_id & letters.
# ---@return    : None
# ----------------------------------------------
def create_volume(disk_id, letters):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    f = open('%s\\tmp1.bat' % tmp_dir, 'w')
    f.write("""diskpart /s %s\\tmp1\n""" % tmp_dir)
    f.close()
    out = os.popen('%s\\tmp1.bat' % tmp_dir).read().decode('GBK').encode('utf-8')

    if disk_id != 0:
        f = open('%s\\tmp2' % tmp_dir, 'w')
        buf = ("""select disk=%s
        clean
        create partition primary
        format fs=NTFS quick
        assign letter=%s""" % (disk_id, letters))
        f.write(buf)
        f.close()
        f = open('%s\\tmp2.bat' % tmp_dir, 'w')
        f.write("""diskpart /s %s\\tmp2\n""" % tmp_dir)
        f.close()
        os.popen('%s\\tmp2.bat' % tmp_dir).read().decode('GBK').encode('utf-8')


# ----------------------------------------------
# ---Author     : weisha
# ---Create     : 2014-01-14
# ---Note       : 查询卷是否online.
# ---@param[in] : volume_list.
# ---@return    :
# ----------------------------------------------
def volume_list_check(volume_list):
    tmp_dir = 'C:\\tmp_dir'
    if not os.path.exists(tmp_dir):
        os.mkdir(tmp_dir)

    f = open('%s\\tmp1' % tmp_dir, 'w')
    buf = ("""list volume""")
    f.write(buf)

    f = open('%s\\tmp1.bat' % tmp_dir, 'w')
    f.write("""diskpart /s %s\\tmp1\n""" % tmp_dir)
    f.close()
    out = os.popen('%s\\tmp1.bat' % tmp_dir).read().decode('GBK').encode('utf-8')
    volume_check = re.findall("\s+.+\s+\d+\s\s+(\w)\s+.+", out)
    for volume in volume_list:
        if volume.upper() not in volume_check:
            return -1
    return 0
if __name__ == '__main__':
    print()