# 区块到齐：建（positioned 镇中心）
execute store result storage rpg:town m.h int 1 run scoreboard players get #h0 rpg_tw
execute store result storage rpg:town m.var int 1 run scoreboard players get #v rpg_tw
data modify storage rpg:town m.sfx set value ""
execute if score #v rpg_tw matches 1 run data modify storage rpg:town m.sfx set value "_snow"
execute if score #v rpg_tw matches 2 run data modify storage rpg:town m.sfx set value "_desert"
execute if score #cur rpg_tw matches 1 run data modify storage rpg:town m.f set value "t1"
execute if score #cur rpg_tw matches 2 run data modify storage rpg:town m.f set value "t2"
execute if score #cur rpg_tw matches 3 run data modify storage rpg:town m.f set value "t3"
execute if score #cur rpg_tw matches 4 run data modify storage rpg:town m.f set value "t4"
execute if score #cur rpg_tw matches 5 run data modify storage rpg:town m.f set value "t5"
execute if score #cur rpg_tw matches 6 run data modify storage rpg:town m.f set value "t6"
execute if score #cur rpg_tw matches 7 run data modify storage rpg:town m.f set value "t7"
execute if score #cur rpg_tw matches 8 run data modify storage rpg:town m.f set value "t8"
execute if score #cur rpg_tw matches 9 run data modify storage rpg:town m.f set value "t9"
execute if score #cur rpg_tw matches 10 run data modify storage rpg:town m.f set value "t10"
execute if score #cur rpg_tw matches 11 run data modify storage rpg:town m.f set value "t11"
execute if score #cur rpg_tw matches 12 run data modify storage rpg:town m.f set value "t12"
execute if score #cur rpg_tw matches 13 run data modify storage rpg:town m.f set value "t13"
execute if score #cur rpg_tw matches 14 run data modify storage rpg:town m.f set value "t14"
execute if score #cur rpg_tw matches 15 run data modify storage rpg:town m.f set value "t15"
execute if score #cur rpg_tw matches 16 run data modify storage rpg:town m.f set value "t16"
execute if score #cur rpg_tw matches 17 run data modify storage rpg:town m.f set value "t17"
execute if score #cur rpg_tw matches 18 run data modify storage rpg:town m.f set value "t18"
execute if score #cur rpg_tw matches 19 run data modify storage rpg:town m.f set value "t19"
execute if score #cur rpg_tw matches 20 run data modify storage rpg:town m.f set value "t20"
execute if score #cur rpg_tw matches 21 run data modify storage rpg:town m.f set value "t21"
execute if score #cur rpg_tw matches 22 run data modify storage rpg:town m.f set value "t22"
execute if score #cur rpg_tw matches 23 run data modify storage rpg:town m.f set value "t23"
execute if score #cur rpg_tw matches 24 run data modify storage rpg:town m.f set value "t24"
scoreboard players operation #var rpg_tw = #v rpg_tw
execute if score #cur rpg_tw matches 1 run function rpg:town/pad/t1
execute if score #cur rpg_tw matches 2 run function rpg:town/pad/t2
execute if score #cur rpg_tw matches 3 run function rpg:town/pad/t3
execute if score #cur rpg_tw matches 4 run function rpg:town/pad/t4
execute if score #cur rpg_tw matches 5 run function rpg:town/pad/t5
execute if score #cur rpg_tw matches 6 run function rpg:town/pad/t6
execute if score #cur rpg_tw matches 7 run function rpg:town/pad/t7
execute if score #cur rpg_tw matches 8 run function rpg:town/pad/t8
execute if score #cur rpg_tw matches 9 run function rpg:town/pad/t9
execute if score #cur rpg_tw matches 10 run function rpg:town/pad/t10
execute if score #cur rpg_tw matches 11 run function rpg:town/pad/t11
execute if score #cur rpg_tw matches 12 run function rpg:town/pad/t12
execute if score #cur rpg_tw matches 13 run function rpg:town/pad/t13
execute if score #cur rpg_tw matches 14 run function rpg:town/pad/t14
execute if score #cur rpg_tw matches 15 run function rpg:town/pad/t15
execute if score #cur rpg_tw matches 16 run function rpg:town/pad/t16
execute if score #cur rpg_tw matches 17 run function rpg:town/pad/t17
execute if score #cur rpg_tw matches 18 run function rpg:town/pad/t18
execute if score #cur rpg_tw matches 19 run function rpg:town/pad/t19
execute if score #cur rpg_tw matches 20 run function rpg:town/pad/t20
execute if score #cur rpg_tw matches 21 run function rpg:town/pad/t21
execute if score #cur rpg_tw matches 22 run function rpg:town/pad/t22
execute if score #cur rpg_tw matches 23 run function rpg:town/pad/t23
execute if score #cur rpg_tw matches 24 run function rpg:town/pad/t24
scoreboard players set #qs rpg_tw 1
scoreboard players set #ph rpg_tw 5
schedule function rpg:town/q/tick 1t
