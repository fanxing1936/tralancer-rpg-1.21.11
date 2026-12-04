scoreboard players set #place_ok rpg_bg 0
execute unless loaded ~-58 ~ ~-118 run return 0
execute unless loaded ~58 ~ ~-118 run return 0
execute unless loaded ~-58 ~ ~-2 run return 0
execute unless loaded ~58 ~ ~-2 run return 0
kill @e[type=minecraft:marker,tag=rpg.bg.throne.1]
kill @e[type=minecraft:marker,tag=rpg.bg.tp.1]
place template rpg:bossgen/throne ~-58 ~0 ~-118 none none 1 0
fill ~-8 ~-1 ~-8 ~8 ~-1 ~8 minecraft:polished_deepslate
fill ~-8 ~ ~-8 ~8 ~6 ~8 minecraft:air
setblock ~ ~ ~ minecraft:crying_obsidian
fill ~7 ~ ~0 ~7 ~3 ~0 minecraft:deepslate_bricks
fill ~4 ~ ~5 ~4 ~3 ~5 minecraft:deepslate_bricks
fill ~-2 ~ ~7 ~-2 ~3 ~7 minecraft:deepslate_bricks
fill ~-6 ~ ~3 ~-6 ~3 ~3 minecraft:deepslate_bricks
fill ~-6 ~ ~-3 ~-6 ~3 ~-3 minecraft:deepslate_bricks
fill ~-2 ~ ~-7 ~-2 ~3 ~-7 minecraft:deepslate_bricks
fill ~4 ~ ~-5 ~4 ~3 ~-5 minecraft:deepslate_bricks
summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.throne","rpg.bg.throne.1"]}
summon minecraft:marker ~-58 ~0 ~-118 {Tags:["rpg.bg.tmp_orig"]}
execute store result score #th_x1 rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.1,limit=1] Pos[0]
execute store result score #th_y1 rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.1,limit=1] Pos[1]
execute store result score #th_z1 rpg_bg run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.1,limit=1] Pos[2]
execute store result storage rpg:bossgen q.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[0]
execute store result storage rpg:bossgen q.y int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[1]
execute store result storage rpg:bossgen q.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[2]
kill @e[type=minecraft:marker,tag=rpg.bg.tmp_orig]
scoreboard players set #bq_k rpg_bg 3
scoreboard players set #bq_i rpg_bg 0
scoreboard players set #bq_n rpg_bg 18
scoreboard players set #bq_st rpg_bg 2
execute if score #bq_st rpg_bg matches 2 run schedule function rpg:bossgen/q/tick 1t
summon minecraft:marker ~7 ~4 ~0 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.1"]}
summon minecraft:marker ~4 ~4 ~5 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.2"]}
summon minecraft:marker ~-2 ~4 ~7 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.3"]}
summon minecraft:marker ~-6 ~4 ~3 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.4"]}
summon minecraft:marker ~-6 ~4 ~-3 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.5"]}
summon minecraft:marker ~-2 ~4 ~-7 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.6"]}
summon minecraft:marker ~4 ~4 ~-5 {Tags:["rpg.bg.tp.1","rpg.bg.tp.1.7"]}
scoreboard players set #th_s1 rpg_bg 1
scoreboard players set #place_ok rpg_bg 1
tellraw @a[distance=..96] ["",{"text":"〖罪之王座〗","color":"#5FD68C","bold":true,"italic":false},{"text":"  前方显现了路西法的罪之王座。","color":"#9C9A94","bold":false,"italic":false}]
