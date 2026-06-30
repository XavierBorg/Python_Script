#!/bin/bash

#define variable
GROUPNAME=$1
SNAPNAME=$2
SNAP_NO=1
#此处定义日志存放路径，/root/spd_script/createSnapLog/目录需提前创建好
LOGFILE=/root/spd_script/mapLog/${GROUPNAME}_SNAP${SNAP_NO}.log
ERRFILE=/root/spd_script/mapLog/${GROUPNAME}_SNAP${SNAP_NO}.err
#此处修改storage IP和用户名
STORAGEIP=172.25.253.57
STORAGEUSER=admin

#define alias
alias snapshotMS='ssh -T ${STORAGEUSER}@${STORAGEIP}'
alias showtime="date '+%Y%m%d %H:%M:%S'"
alias lastday="date -d last-day '+%Y-%m-%d'"
alias today="date '+%Y-%m-%d'"
shopt -s expand_aliases

# 检查存储IP是否联通
echo "================= Check the storage IP and input parameter================="
con_num1=`ping -c 4 ${STORAGEIP} |grep -c icmp_seq`
if [ $con_num1 -ne 4 ] ;then
        echo "`showtime` - ERROR:can not PING STG0126" >> $ERRFILE
        exit 1
else
        echo "`showtime` - PING STG0126 Successful" >> $LOGFILE
fi


# 添加LUN到LUN组(需要提前创建好映射域)
echo "================= LUN mapping to client ================="
mapSnapResult=$(echo "client lungroup addlun -n $GROUPNAME  -l  $SNAPNAME"  | snapshotMS)
mapping_status=$(grep -c "Command completed successfully." <<< "$mapSnapResult")
if [ $mapping_status -ne 1 ] ;then
        echo `showtime` - ERROR:$GROUPNAME ,add lun failed: $SNAPNAME,Please check storage >> $ERRFILE
        exit 1
else
        echo `showtime` - $GROUPNAME ,Add lun successful: $SNAPNAME>>$LOGFILE
        echo "`showtime` - $GROUPNAME ,Add lun successful: $SNAPNAME"
fi


