# -*- coding: utf-8 -*-
# ==============================================================================
# Meio1493: 开源场景建筑、城堡城墙与室内家具场景道具库 (Scene Props)
# 来源：
# 1. 无双3高精建筑模型 (`cheng.brf`, `chengshi.brf`, `fangb.brf`, `huopao.brf`) (18项大型建筑)
# 2. 孤独的狼古风/日风建筑与凉亭合院 (`gulang_jianzhu_01.brf`, `ting01.brf`, `yikeying.brf`) (5项建筑)
# 3. 孤独的狼室内家具、屏风、茶案与文房器皿 (`jiaju01.brf`, `jiajuwuqi01.brf`, etc.) (15项家具摆件)
# ==============================================================================
from header_scene_props import *
from header_operations import *

opensource_scene_props = [
  # ----------------------------------------------------------------------------
  # 1. 无双3 日式城郭、城门、大型武士屋敷与民居建筑 (带完整刚体碰撞 bo_)
  # ----------------------------------------------------------------------------
  ("sw_chengmen",   0, "chengmen",   "bo_chengmen",   []), # 日式主城门
  ("sw_damen",      0, "damen",      "bo_damen",      []), # 阵屋大门
  ("sw_wushiwu",    0, "wushiwu",    "bo_wushiwu",    []), # 武士屋敷
  ("sw_wushiwud",   0, "wushiwud",   "bo_wushiwud",   []), # 武士御殿/上级宅邸
  ("sw_tuqiang",    0, "tuqiang",    "bo_tuqiang",    []), # 和风白墙土塀
  ("sw_dcqiang",    0, "dcqiang",    "bo_dcqiang",    []), # 日式城郭主石垣大墙
  ("sw_cangku",     0, "cangku",     "bo_cangku",     []), # 战国米仓/仓房
  ("sw_mafang",     0, "mafang",     "bo_mafang",     []), # 阵中马房马厩
  ("sw_dian",       0, "dian",       "bo_dian",       []), # 殿堂建筑
  ("sw_wfdian",     0, "wfdian",     "bo_wfdian",     []), # 武家寝殿
  ("sw_nmdian",     0, "nmdian",     "bo_nmdian",     []), # 町人铺面
  ("sw_changwu",    0, "changwu",    "bo_changwu",    []), # 长屋杂兵合宿
  ("sw_caidian",    0, "caidian",    "bo_caidian",    []), # 蔬肆铺位
  ("sw_yupu",       0, "yupu",       "bo_yupu",       []), # 鱼贩铺位
  ("sw_taoqidian",  0, "taoqidian",  "bo_taoqidian",  []), # 陶肆商铺
  ("sw_fanpeng",    0, "fanpeng",    "bo_fanpeng",    []), # 街市遮阳布棚
  ("sw_huopao",     0, "huopao_base","bo_huopao_base",[]), # 战国大筒火炮
  ("sw_paodanxiang",0, "paodanxiang","bo_paodanxiang",[]), # 弹药箱

  # ----------------------------------------------------------------------------
  # 2. 孤独的狼 古风/日风正殿、水榭、凉亭与合院 (带完整刚体碰撞 bo_)
  # ----------------------------------------------------------------------------
  ("gl_jianzhu01",  0, "gulang_jianzhu01", "bo_gulang_jianzhu01", []), # 青瓦重檐正殿
  ("gl_jianzhu02",  0, "gulang_jianzhu02", "bo_gulang_jianzhu02", []), # 水榭楼阁
  ("gl_jianzhu03",  0, "gulang_jianzhu03", "bo_gulang_jianzhu03", []), # 观景回廊大殿
  ("gl_ting01",     0, "ting01",           "bo_ting01",           []), # 园林四角飞檐凉亭
  ("gl_yikeying",   0, "yikeying01",       "bo_yikeying01",       []), # 一颗印合院主宅

  # ----------------------------------------------------------------------------
  # 3. 孤独的狼 室内家具、屏风茶案、坐榻几案与文房器皿
  # ----------------------------------------------------------------------------
  ("gl_jiaju_pingfeng", 0, "jiaju01a", "bo_jiaju01a", []), # 彩绘木屏风
  ("gl_jiaju_zhuo",     0, "jiaju01b", "bo_jiaju01b", []), # 雕花实木茶案
  ("gl_jiaju_ta",       0, "jiaju01c", "bo_jiaju01c", []), # 榻榻米寝榻
  ("gl_jiaju_gui",      0, "jiaju01d", "bo_jiaju01d", []), # 实木置物长柜
  ("gl_jiaju_an",       0, "jiaju01e", "bo_jiaju01e", []), # 案几
  ("gl_tiaoan",         0, "tiaoan02", "0",           []), # 实木长条几
  ("gl_fangdeng",       0, "fangdeng01", "0",         []), # 木方凳
  ("gl_luohanta",       0, "luohanta01", "0",         []), # 罗汉榻
  ("gl_huaan",          0, "huaan01",  "0",           []), # 案上置花几
  ("gl_qintai",         0, "qintai01", "0",           []), # 抚琴古台
  ("gl_tongqi_xunlu",   0, "guofengtongqi01", "0",    []), # 古风香炉/熏香台
  ("gl_bige",           0, "bige01",   "0",           []), # 案头笔搁
  ("gl_maobi",          0, "maobi02",  "0",           []), # 狼毫毛笔
  ("gl_yantai",         0, "yantai02", "0",           []), # 青石端砚
  ("gl_panzi",          0, "panzi01",  "0",           []), # 茶具木托盘
]
