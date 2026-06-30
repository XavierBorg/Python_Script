#!/usr/bin/python3
# -*- coding: utf-8 -*-

from main import conn as con, Vari as v
from multi import  haAuto as m
from pop import lun

if __name__ == '__main__':
    con.connect_device(v.q1_ip[1])
    for i in range(161,193):
        lun_name = 'Thin-LUN-0'+str(i)
        lun.owner_Shift(lun_name,'SP3')

    con.connect_device(v.q2_ip[1])
    for i in range(10, 33):
        lun_name = 'Thin-LUN-00' + str(i)
        lun.owner_Shift(lun_name, 'SP2')

    con.connect_device(v.q2_ip[1])
    for i in range(32, 65):
        lun_name = 'Thin-LUN-00' + str(i)
        lun.owner_Shift(lun_name, 'SP3')