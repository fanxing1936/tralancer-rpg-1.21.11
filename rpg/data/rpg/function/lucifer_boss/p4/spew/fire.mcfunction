# 点名最多 4 名玩家 + 2 个固定散落点，共 6 颗虚空弹
scoreboard players set #orb_n rpg_lub 0
execute as @e[tag=rpg.unit.f,distance=..56,limit=4,sort=random] at @s run function rpg:lucifer_boss/p4/spew/drop_orb
execute if score #orb_n rpg_lub matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~12 ~ ~8 run function rpg:lucifer_boss/p4/spew/drop_orb
execute if score #orb_n rpg_lub matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-12 ~ ~-8 run function rpg:lucifer_boss/p4/spew/drop_orb
execute if score #orb_n rpg_lub matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-8 ~ ~12 run function rpg:lucifer_boss/p4/spew/drop_orb
execute if score #orb_n rpg_lub matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~8 ~ ~-12 run function rpg:lucifer_boss/p4/spew/drop_orb
execute if score #orb_n rpg_lub matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~16 ~ ~ run function rpg:lucifer_boss/p4/spew/drop_orb
# 同时甩出 3 团虚空蛞蝓（1s 后落地成虚空斑）
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~10 ~ ~-6 run function rpg:lucifer_boss/p4/spew/drop_slug
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-10 ~ ~6 run function rpg:lucifer_boss/p4/spew/drop_slug
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~ ~ ~14 run function rpg:lucifer_boss/p4/spew/drop_slug
