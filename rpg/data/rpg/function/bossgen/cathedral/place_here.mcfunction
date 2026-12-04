scoreboard players set #place_ok rpg_bg 0
execute unless loaded ~-55 ~ ~-55 run return 0
execute unless loaded ~55 ~ ~-55 run return 0
execute unless loaded ~-55 ~ ~106 run return 0
execute unless loaded ~55 ~ ~106 run return 0
kill @e[type=minecraft:marker,tag=rpg.bg.cathedral]
kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.door]
kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit]
kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.seat]
kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.bell]
place template rpg:bossgen/cathedral ~-55 ~0 ~-55 none none 1 0
summon minecraft:marker ~0 ~3 ~0 {Tags:["rpg.bg.cathedral"]}
summon minecraft:marker ~0 ~3 ~99 {Tags:["rpg.bg.cathedral.door"]}
summon minecraft:marker ~0 ~3 ~104 {Tags:["rpg.bg.cathedral.exit"]}
summon minecraft:marker ~0 ~4 ~-26 {Tags:["rpg.bg.cathedral.seat"]}
summon minecraft:marker ~0 ~84 ~0 {Tags:["rpg.bg.cathedral.bell"]}
summon minecraft:marker ~-55 ~0 ~-55 {Tags:["rpg.bg.tmp_orig"]}
execute store result score #cath_x rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[0]
execute store result score #cath_y rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[1]
execute store result score #cath_z rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[2]
execute store result storage rpg:bossgen q.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[0]
execute store result storage rpg:bossgen q.y int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[1]
execute store result storage rpg:bossgen q.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[2]
kill @e[type=minecraft:marker,tag=rpg.bg.tmp_orig]
scoreboard players set #bq_k rpg_bg 1
scoreboard players set #bq_i rpg_bg 0
scoreboard players set #bq_n rpg_bg 29
scoreboard players set #bq_st rpg_bg 2
execute if score #bq_st rpg_bg matches 2 run schedule function rpg:bossgen/q/tick 1t
scoreboard players set #cath_built rpg_bg 1
scoreboard players set #cath_pending rpg_bg 0
scoreboard players set #place_ok rpg_bg 1
tellraw @a[distance=..256] ["",{"text":"〖圣城大教堂〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  圣城教廷领的大教堂已落成。","color":"#9C9A94","bold":false,"italic":false}]
