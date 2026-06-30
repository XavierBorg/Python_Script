#!/usr/bin/python3
# -*- coding: utf-8 -*-
from main import conn as con, Vari as v


# 启用本地迁移
def enable_localNDM(local,remote,reserve_local):
    cmd1 = 'echo localmigrate mgt enable -m %s -d %s -r %s  | /odsp/bin/odsp-cli' % (local,remote,reserve_local)
    print(con.cmdResult(cmd1) + "%s enable_localNDM  " % (local) + v.date())


# 禁用本地迁移
def disable_localNDM(local):
    cmd1 = 'echo localmigrate mgt disable -l %s  | /odsp/bin/odsp-cli' % (local)
    print(con.cmdResult(cmd1) + "%s disable_localNDM  " % (local) + v.date())


# 暂停本地迁移
def pause_localNDM(local):
    cmd1 = 'echo localmigrate mgt pause -l %s   | /odsp/bin/odsp-cli' % (local)
    print(con.cmdResult(cmd1) + "%s pause_localNDM  " % (local) + v.date())


# 恢复本地迁移
def resume_localNDM(local):
    cmd1 = 'echo localmigrate mgt resume -l %s   | /odsp/bin/odsp-cli' % (local)
    print(con.cmdResult(cmd1) + "%s resume_localNDM  " % (local) + v.date())





#*******本地迁移************
    #     for i in range(1, 31):
    #         NDM.disable_localNDM('NDM-'+v.lunList[i])
    #         # NDM.pause_localNDM('NDM-' + v.lunList[i])
    #     time.sleep(120)
    #     for i in range(1, 31) :
    #         NDM.enable_localNDM('NDM-'+v.lunList[i],'NDM-NDM-'+v.lunList[i],'yes')
    #         # NDM.resume_localNDM('NDM-' + v.lunList[i])
    #     time.sleep(120)