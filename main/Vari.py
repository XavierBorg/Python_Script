#!/usr/bin/python3
# -*- coding: utf-8 -*-


# 当前时间
def date():
    from main import conn as con
    cmd = 'date +"%m-%d %H:%M:%S"'
    stdin, stdout, stderr = con.ssh.exec_command(env + cmd, 2)
    dev_date = "》" + stdout.read().decode('utf-8')
    # 提示v.date字符串不对，因为stdout.read()后面加了一个逗号，为什么影响这么大
    return dev_date


ownerV2 = ['SP1', 'SP2']
ownerV4 = ['SP1', 'SP2', 'SP3', 'SP4']

# 服务器IP
server_IP = ['0', '172.25.101.8']

d1_ip =['0', '', '']
d2_ip = ['0', '', '']
d1_uuid = '0x00b34206-89dc00ae-df3c5a83-ea55836c'
d2_uuid = '0x00b34206-c41c009c-f5e075aa-e458e152'

# 设备IP
q1_ip = ['0', '172.25.90.51', '172.25.90.52', '172.25.90.53', '172.25.90.54']
fsu1_ip = ['0', '172.26.90.93', '172.26.90.94']
fsu2_ip = ['0', '172.26.90.93', '172.26.90.94']

# pool列表
poolList = ['0', 'Pool-1', 'Pool-2', 'Pool-3', 'Pool-4']

dedupMode = ['adaptive', 'online', 'background']

# 磁盘列表
disk_list = ['0', '1:3:1:8', '1:3:1:9', '1:3:1:12']

# 双控ITL ，57和59的 intiator和target的名字相同
double_init = '''10:00:00:90:fa:a9:0c:e2'''
double_target = ['0', 'FC-Target-1:1:1', 'FC-Target-2:1:1']

# 四控ITL
quadra_init = '''10:00:00:90:fa:92:86:4c'''
quadra_target = ['0', 'FC-Target-1:1:1', 'FC-Target-2:1:1', 'FC-Target-3:1:1', 'FC-Target-4:1:1']

# 与设备连接的地址
env = '''export AXIS2C_HOME=/odsp/webservice/axis;
         export LD_LIBRARY_PATH=/odsp/lib/running:/odsp/webservice/axis/lib:/usr/local/lib:/odsp/net-snmp/lib;
      '''
# 命令执行成功的标志
cmd_ok = "Command completed successfully"
failed = '【faild】'

# 双控的HA状态
s_s = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single'''

d_i = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : idle'''

i_d = '''
SP1 HA Running Status  : idle
SP2 HA Running Status  : double'''

d_p = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : poweroff'''

p_d = '''
SP1 HA Running Status  : poweroff
SP2 HA Running Status  : double'''

# ----------------------------------------
# 四控的HA状态
s_s_s_s = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : single
SP4 HA Running Status  : single'''

d_i_s_s = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : idle
SP3 HA Running Status  : single
SP4 HA Running Status  : single'''

s_s_i_d = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : idle
SP4 HA Running Status  : double'''

s_s_d_i = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : double
SP4 HA Running Status  : idle'''

s_s_d_p = '''
SP1 HA Running Status  : single
SP2 HA Running Status  : single
SP3 HA Running Status  : double
SP4 HA Running Status  : poweroff'''

d_s_s_p = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : single
SP3 HA Running Status  : single
SP4 HA Running Status  : poweroff'''

d_d_i_i = '''
SP1 HA Running Status  : double
SP2 HA Running Status  : double
SP3 HA Running Status  : idle
SP4 HA Running Status  : idle'''

p_d_s_s = '''
SP1 HA Running Status  : poweroff
SP2 HA Running Status  : double
SP3 HA Running Status  : single
SP4 HA Running Status  : single'''

p_s_s_d = '''
SP1 HA Running Status  : poweroff
SP2 HA Running Status  : single
SP3 HA Running Status  : single
SP4 HA Running Status  : double'''

i_i_i_q = '''
SP1 HA Running Status  : idle
SP2 HA Running Status  : idle
SP3 HA Running Status  : idle
SP4 HA Running Status  : quadruple'''

i_i_q_i = '''
SP1 HA Running Status  : idle
SP2 HA Running Status  : idle
SP3 HA Running Status  : quadruple
SP4 HA Running Status  : idle'''

p_p_t_s = '''
SP1 HA Running Status  : poweroff
SP2 HA Running Status  : poweroff
SP3 HA Running Status  : triple
SP4 HA Running Status  : single'''

p_p_s_t = '''
SP1 HA Running Status  : poweroff
SP2 HA Running Status  : poweroff
SP3 HA Running Status  : single
SP4 HA Running Status  : triple'''

q_i_i_i = '''
SP1 HA Running Status  : quadruple
SP2 HA Running Status  : idle
SP3 HA Running Status  : idle
SP4 HA Running Status  : idle'''

i_i_t_s = '''
SP1 HA Running Status  : idle
SP2 HA Running Status  : idle
SP3 HA Running Status  : triple
SP4 HA Running Status  : single'''
