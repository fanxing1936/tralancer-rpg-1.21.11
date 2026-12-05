# 在落点生成一根原作藤蔓模型（rpg:lucifer_vine/spawn）+ 一只隐形可受击碰撞体（20 血）
scoreboard players add #vid rpg_lub 1
function rpg:lucifer_vine/spawn
execute as @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] run scoreboard players set @s rpg_luv_l 240
execute as @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] run scoreboard players operation @s rpg_lub_id = #vid rpg_lub
tag @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] add rpg.lub.qv_root
tag @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] remove rpg.luv.new
summon minecraft:slime ~ ~ ~ {Size:2,NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:20f,Tags:["rpg.lub.qvine","rpg.lub.mob","rpg.lub.qv_new"],attributes:[{id:"minecraft:max_health",base:20f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}
scoreboard players operation @e[tag=rpg.lub.qv_new] rpg_lub_id = #vid rpg_lub
scoreboard players set @e[tag=rpg.lub.qv_new] rpg_lub_t 240
scoreboard players set @e[tag=rpg.lub.qv_new] rpg_lub_cd 40
tag @e[tag=rpg.lub.qv_new] remove rpg.lub.qv_new
