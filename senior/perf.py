#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/6/21
# @Author：xiajunbo
'''
#启用禁用自动性能统计
def auto_perfor(object_type,switch):
    cmd = 'echo system performance modifyauto -t %s -a %s| /odsp/bin/odsp-cli' % (object_type,switch)
    stdin,stdout,stderr = ssh.exec_command(env + cmd)
    res = stdout.read()
    if re.search(cmd_ok, res) == None:
        logger.debug(res)
        print 'enable auto_perfor for %s to %s failed!' % (object_type,switch)
    else:
        print 'enable auto_perfor for %s to %s successfully!' % (object_type,switch)
'''

if __name__ == '__main__':
    print()