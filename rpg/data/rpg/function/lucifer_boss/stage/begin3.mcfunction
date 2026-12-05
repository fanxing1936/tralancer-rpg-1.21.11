# 生成三阶段「撒旦（侵染之心）」载体与前端模型占位/正式 rig（at 战场中心）
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.rig] run function rpg:lucifer_boss/clear_unit
summon minecraft:vindicator ~ ~1 ~ {Tags:["rpg.lub","rpg.demon","rpg.lu.phase3","rpg.lub.s3","rpg.lub.new"],Silent:1b,PersistenceRequired:1b,CustomName:[{"text":"[终战]","color":"#FF6B5E","bold":true,"italic":false},{"text":"撒旦","color":"#E6DFCF","bold":false,"italic":false}],Health:1000f,active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}],attributes:[{id:"minecraft:max_health",base:1000f},{id:"minecraft:attack_damage",base:0f},{id:"minecraft:armor",base:10f},{id:"minecraft:movement_speed",base:0.30f},{id:"minecraft:follow_range",base:64f},{id:"minecraft:knockback_resistance",base:0.7f},{id:"minecraft:scale",base:2.4f}],drop_chances:{mainhand:0f,offhand:0f}}
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_h 1000
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_dm_lord 1
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub 3
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_c 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_st 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_sk 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_t 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_cd 50
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_mc 35
execute as @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new,limit=1] run function rpg:lucifer_boss/refill
tag @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] add rpg.lub.hp
tag @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] remove rpg.lub.new
tag @e[distance=..5] add rpg.lub.pre_s
function rpg:satan_heart/summon
tag @e[distance=..4,tag=!rpg.lub.pre_s,type=!minecraft:player,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display,limit=1,sort=nearest] add rpg.lub.rig_new
tag @e[distance=..6,tag=rpg.lub.pre_s] remove rpg.lub.pre_s
tag @e[tag=rpg.lub.rig_new] add rpg.lub.rig
execute as @e[tag=rpg.lub.rig_new] run data merge entity @s {Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b}
tag @e[tag=rpg.lub.rig_new] remove rpg.lub.rig_new
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/emerge
scoreboard players set #fight rpg_lub 1
scoreboard players set #stage rpg_lub 3
scoreboard players set #empty rpg_lub 0
scoreboard players set #wipe_t rpg_lub 0
scoreboard players set #borrow_pct rpg_lub 0
scoreboard players set #keep_pos rpg_lub 0
scoreboard players set #duet_n rpg_lub 0
scoreboard players set #duet_rot rpg_lub 0
scoreboard players set #apple_t rpg_lub 1200
scoreboard players set #truth_t rpg_lub 0
scoreboard players set #m3_cancel rpg_lub 0
scoreboard players set #s3_rot rpg_lub 0
bossbar set rpg:lucifer_boss name {"text":"撒旦 · 侵染之心","color":"#FF6B5E"}
bossbar set rpg:lucifer_boss max 1000
bossbar set rpg:lucifer_boss value 1000
bossbar set rpg:lucifer_boss visible true
function rpg:lufinal/bar/stage {n:3}
