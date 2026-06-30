#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo

import time
from main import conn as con, Vari as v


# 磁盘初始化：上电+初始化+下电+上电
def diskAll(disk_list):
    for i in range(0, len(disk_list)):  # 磁盘遍历
        cmd1 = ('echo yes | /odsp/bin/odsp-cli -e "disk mgt force_init -d %s"' % disk_list[i])
        cmd2 = ('echo  yes | /odsp/bin/odsp-cli -e"disk mgt safe_remove -d %s"' % disk_list[i])
        cmd3 = ('echo  disk mgt add -d %s| /odsp/bin/odsp-cli' % disk_list[i])
        print(con.cmdResult(cmd3) + "%s add disk  " % (disk_list[i]) + v.date())  # 上电
        time.sleep(10)
        print(con.cmdResult(cmd1) + "%s foce_init  " % (disk_list[i]) + v.date())  # 初始化
        time.sleep(10)
        print(con.cmdResult(cmd2) + "%s safe_remove  " % (disk_list[i]) + v.date())  # 下电
        time.sleep(30)
        print(con.cmdResult(cmd3) + "%s add  " % (disk_list[i]) + v.date())  # 上电
        time.sleep(10)


# 磁盘上电
def add(disk_list):
    for i in range(0, len(disk_list)):  # 磁盘遍历
        cmd1 = ('echo  disk mgt add -d %s| /odsp/bin/odsp-cli' % disk_list[i])
        print(con.cmdResult(cmd1) + "%s add disk  " % (disk_list[i]) + v.date())  # 上电
        time.sleep(10)


# 磁盘下电
def remove(disk_list):
    for i in range(0, len(disk_list)):  # 磁盘遍历
        cmd1 = ('echo  yes | /odsp/bin/odsp-cli -e"disk mgt safe_remove -d %s"' % disk_list[i] )
        print(con.cmdResult(cmd1) + "%s remove disk  " % (disk_list[i]) + v.date())  # 下电
        time.sleep(10)


# reset FSU
def reset_fsu(fsu_name,slot):
    cmd1 = ('echo  yes | /odsp/bin/odsp-cli -e"update mgt resetdsu -d %s -f  %s"' % (fsu_name,slot) )
    print(con.cmdResult(cmd1) + "reset FSU %s %s  " % (fsu_name,slot) + v.date())
    time.sleep(600)


'''
#获取预检测磁盘列表+从预检测中心移除磁盘+添加磁盘到预检测中心
def get_detectcenterdisk_remove_add_disk():
	print "STEP : get_detectcenterdisks  @@@@" + time.strftime('%Y%m%d--%H:%M:%S')
	time.sleep(30)
	cmd = 'echo disk detectcenter getlist | /odsp/bin/odsp-cli'
	stdin,stdout,stderr = ssh.exec_command(env + cmd)
	res = stdout.read()
	#print res
	name_disk_list=re.findall('Name: Disk.(.*)',res)
	print name_disk_list
	print "STEP : removedisks from disk detectcenter @@@@" + time.strftime('%Y%m%d--%H:%M:%S')
	for name in name_disk_list :
		#print '%s' %name
		cmd='echo disk detectcenter removedisk -d  %s | /odsp/bin/odsp-cli' %name
		stdin,stdout,stderr = ssh.exec_command(env + cmd)
		res=stdout.read()
		if re.search(cmd_ok,res) == None:
			print 'removedisk %s from disk detectcenter err'%name
			logger.debug(res)
			continue
		else:
			print "removedisk %s from disk detectcenter successfully"%name
        time.sleep(60)
        print "STEP : adddisks disk to  detectcenter @@@@" + time.strftime('%Y%m%d--%H:%M:%S')
        for name in name_disk_list :            
                cmd='echo disk detectcenter adddisk -d  %s | /odsp/bin/odsp-cli' %name
	        stdin,stdout,stderr = ssh.exec_command(env + cmd)
	        res=stdout.read()
	        if re.search(cmd_ok,res) == None:
			print 'adddisk %s to disk detectcenter err'%name
			logger.debug(res)
			continue
		else:
			print "adddisk %s to disk detectcenter successfully"%name

#启用预检测中心
def start_detectcenter():
    cmd = 'echo  disk detectcenter startcenter | /odsp/bin/odsp-cli' 
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()    
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'start detectcenter failed!'        
    else:
        print 'start detectcenter successfully!' 

#禁用预检测中心
def stop_detectcenter():
    cmd = 'echo  disk detectcenter stopcenter | /odsp/bin/odsp-cli' 
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()    
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'stop detectcenter failed!'        
    else:
        print 'stop detectcenter successfully!' 
        #安全拔盘
def safe_remove_disk(disk):
    cmd = 'echo disk mgt safe_remove -d %s| /odsp/bin/odsp-cli' %disk
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    safe-remove disk-%s failed!' % disk        
    else:
        print '    safe-remove disk-%s successfully!' % disk
#添加磁盘
def add_disk(disk):
    cmd = 'echo disk mgt add -d %s| /odsp/bin/odsp-cli' %disk
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()    
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    add disk-%s failed!' % disk        
    else:
        print '    add disk-%s successfully!' % disk  

#----------------------------------------------
#---Author     : kedandan
#---Create     : 2016-07-28
#---Note       : DSU相关           
#----------------------------------------------
#安全拔盘
def reset_dsu(dsu):
    cmd = 'echo update mgt resetdsu -d %s| /odsp/bin/odsp-cli' %dsu
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print '    reset dsu:%s failed!' % dsu        
    else:
        print '    reset dsu:%s successfully!' % dsu
        '''


if __name__ == '__main__':
    con.connect_device(v.q1_ip[1])
    disk = [
        '101:0:1:6', '101:0:1:7', '101:0:1:8', '101:0:1:9', '101:0:1:10',
        '101:0:1:11', '101:0:1:12', '101:0:1:13', '101:0:1:14', '101:0:1:15',
        '101:0:1:16', '101:0:1:17', '101:0:1:18', '101:0:1:19', '101:0:1:20',
        '101:0:1:21', '101:0:1:22', '101:0:1:23', '101:0:1:24', '101:0:1:25'
    ]
    # '101:0:1:1', '101:0:1:2','101:0:1:3', '101:0:1:4', '101:0:1:5',,
    diskAll(disk)
    # count = 0
    # while True:
    #     count = count + 1
    #     print(count)
    #     reset_fsu("100:0:1", "fp1")
    #     time.sleep(1800)
    #     reset_fsu("100:0:1", "fp2")
    #     time.sleep(1800)
