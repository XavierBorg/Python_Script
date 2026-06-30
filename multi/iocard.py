#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Date：  2024/8/1
# @Author：xiajunbo
import time
from main import Vari as v
from pop import Driver


# 上下电IO插卡
def upDown_IOCard():
    ioCard = ['1']
    ioCard1 = ['3']
    count = 0
    while True:
        count = count + 1
        print (count)
        Driver.down_ioCard(v.q1_ip[1], ioCard)
        time.sleep(300)
        Driver.up_ioCard(v.q1_ip[1], ioCard)
        time.sleep(300)

        Driver.down_ioCard(v.q1_ip[2], ioCard1)
        time.sleep(300)
        Driver.up_ioCard(v.q1_ip[2], ioCard1)
        time.sleep(300)


if __name__ == '__main__':

    upDown_IOCard()