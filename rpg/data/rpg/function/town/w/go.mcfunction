# 激活（as 种子 at 镇中心）：#R 旋转、#var 材质、#id 普查编号（0 = 普查外的空镇）
scoreboard players set #c2 rpg_tw 2
execute store result score #yw rpg_tw run data get entity @s Rotation[0]
scoreboard players set #R rpg_tw 0
execute if score #yw rpg_tw matches 80..100 run scoreboard players set #R rpg_tw 1
execute if score #yw rpg_tw matches 170..190 run scoreboard players set #R rpg_tw 2
execute if score #yw rpg_tw matches -190..-170 run scoreboard players set #R rpg_tw 2
execute if score #yw rpg_tw matches 260..280 run scoreboard players set #R rpg_tw 3
execute if score #yw rpg_tw matches -100..-80 run scoreboard players set #R rpg_tw 3
scoreboard players set #var rpg_tw 0
execute if data entity @s {data:{v:"s"}} run scoreboard players set #var rpg_tw 1
execute if data entity @s {data:{v:"d"}} run scoreboard players set #var rpg_tw 2
execute store result score #cx rpg_tw run data get entity @s Pos[0] 2
execute store result score #cz rpg_tw run data get entity @s Pos[2] 2
scoreboard players remove #cx rpg_tw 1
scoreboard players remove #cz rpg_tw 1
scoreboard players operation #cx rpg_tw /= #c2 rpg_tw
scoreboard players operation #cz rpg_tw /= #c2 rpg_tw
scoreboard players set #id rpg_tw 0
execute if score #s1 rpg_tw matches 1..3 if score #cx rpg_tw = #x1 rpg_tw if score #cz rpg_tw = #z1 rpg_tw run scoreboard players set #id rpg_tw 1
execute if score #s2 rpg_tw matches 1..3 if score #cx rpg_tw = #x2 rpg_tw if score #cz rpg_tw = #z2 rpg_tw run scoreboard players set #id rpg_tw 2
execute if score #s3 rpg_tw matches 1..3 if score #cx rpg_tw = #x3 rpg_tw if score #cz rpg_tw = #z3 rpg_tw run scoreboard players set #id rpg_tw 3
execute if score #s4 rpg_tw matches 1..3 if score #cx rpg_tw = #x4 rpg_tw if score #cz rpg_tw = #z4 rpg_tw run scoreboard players set #id rpg_tw 4
execute if score #s5 rpg_tw matches 1..3 if score #cx rpg_tw = #x5 rpg_tw if score #cz rpg_tw = #z5 rpg_tw run scoreboard players set #id rpg_tw 5
execute if score #s6 rpg_tw matches 1..3 if score #cx rpg_tw = #x6 rpg_tw if score #cz rpg_tw = #z6 rpg_tw run scoreboard players set #id rpg_tw 6
execute if score #s7 rpg_tw matches 1..3 if score #cx rpg_tw = #x7 rpg_tw if score #cz rpg_tw = #z7 rpg_tw run scoreboard players set #id rpg_tw 7
execute if score #s8 rpg_tw matches 1..3 if score #cx rpg_tw = #x8 rpg_tw if score #cz rpg_tw = #z8 rpg_tw run scoreboard players set #id rpg_tw 8
execute if score #s9 rpg_tw matches 1..3 if score #cx rpg_tw = #x9 rpg_tw if score #cz rpg_tw = #z9 rpg_tw run scoreboard players set #id rpg_tw 9
execute if score #s10 rpg_tw matches 1..3 if score #cx rpg_tw = #x10 rpg_tw if score #cz rpg_tw = #z10 rpg_tw run scoreboard players set #id rpg_tw 10
execute if score #s11 rpg_tw matches 1..3 if score #cx rpg_tw = #x11 rpg_tw if score #cz rpg_tw = #z11 rpg_tw run scoreboard players set #id rpg_tw 11
execute if score #s12 rpg_tw matches 1..3 if score #cx rpg_tw = #x12 rpg_tw if score #cz rpg_tw = #z12 rpg_tw run scoreboard players set #id rpg_tw 12
execute if score #s13 rpg_tw matches 1..3 if score #cx rpg_tw = #x13 rpg_tw if score #cz rpg_tw = #z13 rpg_tw run scoreboard players set #id rpg_tw 13
execute if score #s14 rpg_tw matches 1..3 if score #cx rpg_tw = #x14 rpg_tw if score #cz rpg_tw = #z14 rpg_tw run scoreboard players set #id rpg_tw 14
execute if score #s15 rpg_tw matches 1..3 if score #cx rpg_tw = #x15 rpg_tw if score #cz rpg_tw = #z15 rpg_tw run scoreboard players set #id rpg_tw 15
execute if score #s16 rpg_tw matches 1..3 if score #cx rpg_tw = #x16 rpg_tw if score #cz rpg_tw = #z16 rpg_tw run scoreboard players set #id rpg_tw 16
execute if score #s17 rpg_tw matches 1..3 if score #cx rpg_tw = #x17 rpg_tw if score #cz rpg_tw = #z17 rpg_tw run scoreboard players set #id rpg_tw 17
execute if score #s18 rpg_tw matches 1..3 if score #cx rpg_tw = #x18 rpg_tw if score #cz rpg_tw = #z18 rpg_tw run scoreboard players set #id rpg_tw 18
execute if score #s19 rpg_tw matches 1..3 if score #cx rpg_tw = #x19 rpg_tw if score #cz rpg_tw = #z19 rpg_tw run scoreboard players set #id rpg_tw 19
execute if score #s20 rpg_tw matches 1..3 if score #cx rpg_tw = #x20 rpg_tw if score #cz rpg_tw = #z20 rpg_tw run scoreboard players set #id rpg_tw 20
scoreboard players operation #wcur rpg_tw = #id rpg_tw
execute positioned ~-128 -64 ~-128 run tag @e[type=minecraft:marker,tag=rpg.tw.r.h,dx=256,dy=1100,dz=256] add rpg.tw.fq
execute positioned ~-128 -64 ~-128 run scoreboard players set @e[type=minecraft:marker,tag=rpg.tw.r.h,dx=256,dy=1100,dz=256] rpg_tw 0
tag @s remove rpg.tw.seed
tag @s add rpg.tw.ctr
tag @s add rpg.tw.pave
scoreboard players operation @s rpg_tw_id = #id rpg_tw
data modify storage rpg:town pv set value {}
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"wheat_0"}} run function rpg:town/w/pv/wheat_0_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"wheat_0"}} run function rpg:town/w/pv/wheat_0_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"wheat_0"}} run function rpg:town/w/pv/wheat_0_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"wheat_0"}} run function rpg:town/w/pv/wheat_0_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"wheat_1"}} run function rpg:town/w/pv/wheat_1_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"wheat_1"}} run function rpg:town/w/pv/wheat_1_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"wheat_1"}} run function rpg:town/w/pv/wheat_1_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"wheat_1"}} run function rpg:town/w/pv/wheat_1_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"wheat_2"}} run function rpg:town/w/pv/wheat_2_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"wheat_2"}} run function rpg:town/w/pv/wheat_2_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"wheat_2"}} run function rpg:town/w/pv/wheat_2_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"wheat_2"}} run function rpg:town/w/pv/wheat_2_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"fief_0"}} run function rpg:town/w/pv/fief_0_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"fief_0"}} run function rpg:town/w/pv/fief_0_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"fief_0"}} run function rpg:town/w/pv/fief_0_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"fief_0"}} run function rpg:town/w/pv/fief_0_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"fief_1"}} run function rpg:town/w/pv/fief_1_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"fief_1"}} run function rpg:town/w/pv/fief_1_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"fief_1"}} run function rpg:town/w/pv/fief_1_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"fief_1"}} run function rpg:town/w/pv/fief_1_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"fief_2"}} run function rpg:town/w/pv/fief_2_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"fief_2"}} run function rpg:town/w/pv/fief_2_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"fief_2"}} run function rpg:town/w/pv/fief_2_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"fief_2"}} run function rpg:town/w/pv/fief_2_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"ferry_0"}} run function rpg:town/w/pv/ferry_0_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"ferry_0"}} run function rpg:town/w/pv/ferry_0_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"ferry_0"}} run function rpg:town/w/pv/ferry_0_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"ferry_0"}} run function rpg:town/w/pv/ferry_0_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"ferry_1"}} run function rpg:town/w/pv/ferry_1_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"ferry_1"}} run function rpg:town/w/pv/ferry_1_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"ferry_1"}} run function rpg:town/w/pv/ferry_1_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"ferry_1"}} run function rpg:town/w/pv/ferry_1_3
execute if score #R rpg_tw matches 0 if data entity @s {data:{l:"ferry_2"}} run function rpg:town/w/pv/ferry_2_0
execute if score #R rpg_tw matches 1 if data entity @s {data:{l:"ferry_2"}} run function rpg:town/w/pv/ferry_2_1
execute if score #R rpg_tw matches 2 if data entity @s {data:{l:"ferry_2"}} run function rpg:town/w/pv/ferry_2_2
execute if score #R rpg_tw matches 3 if data entity @s {data:{l:"ferry_2"}} run function rpg:town/w/pv/ferry_2_3
scoreboard players set #pt rpg_tw 0
scoreboard players set #busy rpg_tw 1
