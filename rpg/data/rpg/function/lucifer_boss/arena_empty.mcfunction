scoreboard players add #empty rpg_lub 1
execute if score #empty rpg_lub matches 1200.. run return run function rpg:lucifer_boss/lose
# 全员阵亡判定：曾有人参战、场内已无活人、且所有参战者均有阵亡计数
execute unless score #had_player rpg_lub matches 1 run return 0
execute store result score #alive_p rpg_lub if entity @e[type=minecraft:player,tag=rpg.lub.part,scores={rpg_lub_dead=0}]
execute if score #alive_p rpg_lub matches 0 run scoreboard players add #wipe_t rpg_lub 1
execute if score #wipe_t rpg_lub matches 60.. run function rpg:lucifer_boss/lose
