$scoreboard players set #s$(i) rpg_tw 3
$execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s rpg_tw_id matches $(i) store result score #sx$(i) rpg_tw run data get entity @s Pos[0]
$execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s rpg_tw_id matches $(i) store result score #sy$(i) rpg_tw run data get entity @s Pos[1]
$execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s rpg_tw_id matches $(i) store result score #sz$(i) rpg_tw run data get entity @s Pos[2]
# 镇型（标题用）：#ty<i> 0 乡村 1 小城 2 渡口
$scoreboard players set #ty$(i) rpg_tw 0
$execute if data entity @s {data:{t:"fief"}} run scoreboard players set #ty$(i) rpg_tw 1
$execute if data entity @s {data:{t:"ferry"}} run scoreboard players set #ty$(i) rpg_tw 2
$scoreboard players set #built rpg_tw $(i)
function #rpg:town_built
