# 进镇标题（as/at 玩家）；#w -1 = 没人住的空镇（普查分国之外多出来的镇位）
scoreboard players set #w rpg_tw 0
execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.tw.c,distance=..100,limit=1,sort=nearest] run scoreboard players operation #w rpg_tw = @s rpg_tw_id
execute if score #w rpg_tw matches 0 if entity @e[type=minecraft:marker,tag=rpg.tw.ec,distance=..100] run scoreboard players set #w rpg_tw -1
execute if score #w rpg_tw = @s rpg_tw_at run return 0
scoreboard players operation @s rpg_tw_at = #w rpg_tw
execute if score #w rpg_tw matches 0 run return 0
function rpg:explore/town_visit
execute if score #w rpg_tw matches 1..20 if score @s rpg_ob matches 100 run function rpg:guide/tip/town
execute if score #w rpg_tw = @s rpg_tw_home run return run function rpg:town/title_home
function rpg:town/title
