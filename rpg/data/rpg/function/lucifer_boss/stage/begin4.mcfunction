# 生成四阶段「艾斯卡顿（复仇形态）」载体与前端模型 rig（at 坑心）
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.rig] run function rpg:lucifer_boss/clear_unit
summon minecraft:vindicator ~ ~1 ~ {Tags:["rpg.lub","rpg.demon","rpg.lu.phase4","rpg.lub.s4","rpg.lub.new"],Silent:1b,PersistenceRequired:1b,CustomName:[{"text":"[终战]","color":"#C9A646","bold":true,"italic":false},{"text":"艾斯卡顿","color":"#E6DFCF","bold":false,"italic":false}],Health:1000f,active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}],attributes:[{id:"minecraft:max_health",base:1000f},{id:"minecraft:attack_damage",base:0f},{id:"minecraft:armor",base:12f},{id:"minecraft:movement_speed",base:0.26f},{id:"minecraft:follow_range",base:64f},{id:"minecraft:knockback_resistance",base:1.0f},{id:"minecraft:scale",base:3.0f}],drop_chances:{mainhand:0f,offhand:0f}}
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_h 1000
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_dm_lord 1
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub 4
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_c 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_st 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_sk 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_t 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_cd 50
execute as @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new,limit=1] run function rpg:lucifer_boss/refill
tag @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] add rpg.lub.hp
tag @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] remove rpg.lub.new
tag @e[distance=..5] add rpg.lub.pre_s
function rpg:eschaton/summon
tag @e[distance=..4,tag=!rpg.lub.pre_s,type=!minecraft:player,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display,limit=1,sort=nearest] add rpg.lub.rig_new
tag @e[distance=..6,tag=rpg.lub.pre_s] remove rpg.lub.pre_s
tag @e[tag=rpg.lub.rig_new] add rpg.lub.rig
execute as @e[tag=rpg.lub.rig_new] run data merge entity @s {Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b}
tag @e[tag=rpg.lub.rig_new] remove rpg.lub.rig_new
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/spawn
scoreboard players set #fight rpg_lub 1
scoreboard players set #stage rpg_lub 4
scoreboard players set #empty rpg_lub 0
scoreboard players set #wipe_t rpg_lub 0
scoreboard players set #borrow_pct rpg_lub 0
scoreboard players set #keep_pos rpg_lub 0
scoreboard players set #pool_r rpg_lub 4
scoreboard players set #pull_n rpg_lub 0
scoreboard players set #enraged rpg_lub 0
scoreboard players set #sins_one_done rpg_lub 0
scoreboard players set #pinwheel_cd rpg_lub 0
scoreboard players set #m4_active rpg_lub 0
scoreboard players set #s4_rot rpg_lub 0
function rpg:lufinal/fx/pool/radius {r:4}
bossbar set rpg:lucifer_boss name {"text":"艾斯卡顿 · The Eschaton","color":"#C9A646"}
bossbar set rpg:lucifer_boss max 1000
bossbar set rpg:lucifer_boss value 1000
bossbar set rpg:lucifer_boss visible true
function rpg:lufinal/bar/stage {n:4}
