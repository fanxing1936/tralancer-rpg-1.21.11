# 汇总所有参战玩家名字串写入 storage rpg:lufinal fk.players，并调用 rpg:lufinal/say/u15。
data modify storage rpg:lufinal fk set value {players:"",cur:""}
scoreboard players set #fk_cnt rpg_lub 0
execute as @e[type=minecraft:player,tag=rpg.lub.part] run function rpg:lucifer_boss/fk/add_one
execute if score #fk_cnt rpg_lub matches 0 as @e[type=minecraft:player,distance=..96] run function rpg:lucifer_boss/fk/add_one
execute if score #fk_cnt rpg_lub matches 0 run data modify storage rpg:lufinal fk.players set value "行者"
function rpg:lufinal/say/u15 with storage rpg:lufinal fk
