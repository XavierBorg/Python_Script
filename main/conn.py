#!/usr/bin/python3
# -*- coding: utf-8 -*-
import sys, re, paramiko, time, socket, logging
from main import Vari as v
import warnings
from cryptography.utils import CryptographyDeprecationWarning
warnings.filterwarnings("ignore", category=CryptographyDeprecationWarning)


# ----执行命令模块----------
# 函数返回successfully 失败则停止程序  --日志记录命令和结果，
def cmdResult(cmd):
    try:
        stdin, stdout, stderr = ssh.exec_command(v.env + cmd, 2)
        # res = v.date() + 'cmd: ' + cmd + '\n' + 'res: ' + stdout.read()  # 命令+结果
        res = 'cmd: ' + cmd + '\n' + stdout.read().decode('utf-8')  # 命令+结果
        logger.info(res)
        if re.search("Command completed successfully", res) is None:
            stopScript()
        else:
            return "【Success】"
        disconnect_device()
    # 该函数可能是用来通过SSH执行一个命令，并且设置了10秒的超时时间。
    # 如果在这个过程中发生了 socket.error 异常（这通常意味着网络通信中出现了问题），代码会捕获这个异常，并通过 pass 语句忽略它，不执行任何操作
    except socket.error:
        return "Cmd not be operated"  # 可能是设备输入命令，一直卡住没有返回
        pass


# 函数只返回命令输出 --日志记录命令和结果
def cmdReturn(cmd):
    try:
        stdin, stdout, stderr = ssh.exec_command(v.env + cmd, 2)
        # 这个stdout.read()好像只能获取一次，所以需要先赋值给res再调用，否则第二次就会输出为空
        res = stdout.read()
        res1 = 'cmd: ' + cmd + '\n' + 'res: ' + res.decode('utf-8')  # 命令+结果
        # time.sleep(1)
        logger.info(res1)
        # print(res1)
        return res.decode('utf-8')
    except socket.error:
        return "Cmd not be operated"  # 可能是设备输入命令，一直卡住没有返回
        pass


# 命令执行失败，中止脚本
def stopScript():
    print('Exception Occurred, Stop Script！')
    exit(sys.exit())


# -----连接设备模块------
# ssh连接初始化，允许连接不在know_hosts文件中的主机
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
paramiko.util.log_to_file("error.log")


# 连接设备
def connect_device(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='1')  # 账号密码
        logger.debug(" Connect device OK ----%s" % ip_addr)
    except paramiko.AuthenticationException:  # 身份验证失败
        logger.info("Can't connect device for authentication failed! ----%s" % ip_addr)
    except socket.error:  # 连接不上，可能是IP，设备关机等等
        logger.info("Can't connect device for unable reach server! ----%s" % ip_addr)


# 连接服务器（区别仅密码不同）
def connect_server(ip_addr):
    try:
        ssh.connect(ip_addr, username='root', password='sp-cc123')  # 账号密码
        logger.debug("Connect server OK! (%s)" % ip_addr)
    except paramiko.AuthenticationException:
        logger.info("Can't connect server for authentication failed!(%s)" % ip_addr)
    except socket.error:
        logger.info("Can't connect server for unable reach server!" % ip_addr)


# 检查流量是否中断
def check_vdbench(server_ip):
    connect_device(server_ip)
    # 检测vdbench程序是否在运行
    cmd = 'ps aux | grep vdbench | grep -v "grep"'
    stdin, stdout, stderr = ssh.exec_command(v.env + cmd)
    res1 = stdout.read().decode('utf-8')
    # print res1
    logger.info(res1)
    if re.search("vdbench", res1) is None:
        print("data error")
        sys.exit()
    # print("vdbench run normal")
    disconnect_device()


# 断开连接
def disconnect_device():
    ssh.close()
    logger.debug("Disconnect ok")


# 执行命令
def ssh_exec_timeout(cmd, sec):
    tran = ssh.get_transport()
    chan = tran.open_session()
    chan.settimeout(sec)
    chan.exec_command(cmd)


# ----LOG日志模块 --------------
# 1、创建一个logger并设置日志等级
logger = logging.getLogger("LOG")
logger.setLevel(logging.DEBUG)
# 2、创建一个FileHeader ,并将日志写入到指定的日志文件中
logFile = '../LOG/'
ch = logging.FileHandler((logFile) + time.strftime(' %m-%d  %H-%M-%S'))
ch.setLevel(logging.DEBUG)
# 3、定义Header的日志输出格式
formatter = logging.Formatter("【%(asctime)s】" + '\n' + "%(message)s  " + '\n')
# formatter = logging.Formatter("v.date()"+"%(message)s  " + '\n')
ch.setFormatter(formatter)
# 4、最后一步添加Header
logger.addHandler(ch)

if __name__ == '__main__':
    print()
