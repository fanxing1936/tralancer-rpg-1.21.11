scoreboard players set #place_ok rpg_bg 0
execute unless loaded ~-37 ~ ~-37 run return 0
execute unless loaded ~37 ~ ~-37 run return 0
execute unless loaded ~-37 ~ ~37 run return 0
execute unless loaded ~37 ~ ~37 run return 0
kill @e[type=minecraft:marker,tag=rpg.bg.outpost]
kill @e[type=minecraft:marker,tag=rpg.bg.outpost.gate]
place template rpg:bossgen/lone_fort_outpost ~-37 ~-5 ~-37 none none 1 0
summon minecraft:marker ~-13 ~27 ~10 {Tags:["rpg.bg.outpost"]}
summon minecraft:marker ~33 ~4 ~-27 {Tags:["rpg.bg.outpost.gate"]}
summon minecraft:marker ~-37 ~-5 ~-37 {Tags:["rpg.bg.tmp_orig"]}
execute store result score #out_x rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] Pos[0]
execute store result score #out_y rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] Pos[1]
execute store result score #out_z rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] Pos[2]
execute store result storage rpg:bossgen q.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[0]
execute store result storage rpg:bossgen q.y int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[1]
execute store result storage rpg:bossgen q.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[2]
kill @e[type=minecraft:marker,tag=rpg.bg.tmp_orig]
scoreboard players set #bq_k rpg_bg 2
scoreboard players set #bq_i rpg_bg 0
scoreboard players set #bq_n rpg_bg 12
scoreboard players set #bq_st rpg_bg 2
execute if score #bq_st rpg_bg matches 2 run schedule function rpg:bossgen/q/tick 1t
scoreboard players set #outpost_built rpg_bg 1
scoreboard players set #place_ok rpg_bg 1
tellraw @a[distance=..128] ["",{"text":"〖圣殿前哨〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  远方山丘上矗立着一座圣殿骑士团前哨要塞。","color":"#9C9A94","bold":false,"italic":false}]
