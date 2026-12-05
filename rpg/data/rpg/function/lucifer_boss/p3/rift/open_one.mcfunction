scoreboard players add #rid rpg_lub 1
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.rift_mk","rpg.lub.r_new"]}
summon minecraft:slime ~ ~ ~ {Size:2,NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:40f,Tags:["rpg.lub.rift","rpg.lub.mob","rpg.lub.r_new"],attributes:[{id:"minecraft:max_health",base:40f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}
scoreboard players operation @e[tag=rpg.lub.r_new] rpg_lub_id = #rid rpg_lub
scoreboard players set @e[tag=rpg.lub.r_new] rpg_lub_t 200
tag @e[tag=rpg.lub.r_new] remove rpg.lub.r_new
execute as @e[type=minecraft:marker,tag=rpg.lub.rift_mk,limit=1,sort=nearest] at @s run function rpg:lucifer_boss/p3/rift/fx_open
# 每道涌出 1 名七柱随机罪仆（遵循上限 4）与 2 只末影螨（遵循上限 10）
function rpg:lucifer_boss/p3/rift/spawn_servant
function rpg:lucifer_boss/p3/rift/spawn_mite
function rpg:lucifer_boss/p3/rift/spawn_mite
