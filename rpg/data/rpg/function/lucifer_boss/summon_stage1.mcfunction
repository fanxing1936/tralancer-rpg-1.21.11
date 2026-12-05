kill @e[type=minecraft:marker,tag=rpg.lub.center]
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.center"]}
summon minecraft:vindicator ~ ~1 ~ {Tags:["rpg.lub","rpg.demon","rpg.lub.new"],Silent:1b,PersistenceRequired:1b,CustomName:[{"text":"[最终]","color":"#5FD68C","bold":true,"italic":false},{"text":"路西法","color":"#5FD68C","bold":false,"italic":false}],Health:1000f,active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b},{id:"minecraft:speed",duration:-1,amplifier:1,show_particles:0b}],attributes:[{id:"minecraft:max_health",base:1000f},{id:"minecraft:attack_damage",base:11f},{id:"minecraft:attack_knockback",base:2f},{id:"minecraft:armor",base:8f},{id:"minecraft:follow_range",base:64f},{id:"minecraft:knockback_resistance",base:0.5f}],drop_chances:{mainhand:0f,offhand:0f}}
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_h 1000
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_dm_lord 1
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub 1
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_c 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_k 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_b 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_j 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_stag 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_lub_m2 0
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] rpg_dm_cd 60
tag @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.new] remove rpg.lub.new
scoreboard players set #fight rpg_lub 1
scoreboard players set #stage rpg_lub 1
scoreboard players set #empty rpg_lub 0
scoreboard players set #wipe_t rpg_lub 0
scoreboard players set #had_player rpg_lub 0
scoreboard players set #tick rpg_lub 0
scoreboard players set #pc rpg_lub 1
scoreboard players set #bag rpg_lub 252
scoreboard players set #last_lord rpg_lub 0
scoreboard players set #borrow_pct rpg_lub 0
scoreboard players set #keep_pos rpg_lub 0
scoreboard players set #p1_ult_n rpg_lub 0
scoreboard players set #p2_ult_n rpg_lub 0
scoreboard players set #m1_done rpg_lub 0
scoreboard players set #m2_done rpg_lub 0
scoreboard players set #m3_done rpg_lub 0
scoreboard players set #m4_done rpg_lub 0
scoreboard players set #m4_active rpg_lub 0
scoreboard players set #vo_l02 rpg_lub 0
scoreboard players set #vo_l04 rpg_lub 0
scoreboard players set #vo_l06 rpg_lub 0
scoreboard players set #vo_l07 rpg_lub 0
scoreboard players set #vo_l08 rpg_lub 0
scoreboard players set #vo_l14 rpg_lub 0
scoreboard players set #vo_l15 rpg_lub 0
scoreboard players set #vo_l16 rpg_lub 0
tag @e[type=minecraft:player] remove rpg.lub.part
tag @e[type=minecraft:player] remove rpg.lub.part_init
tag @e[type=minecraft:player] remove rpg.lub.sanct
function rpg:lufinal/vo/reset
bossbar set rpg:lucifer_boss name {"text":"\ue214\ue1f4\ue1f0\ue1f8","font":"rpg:lucifer_boss"}
bossbar set rpg:lucifer_boss max 1000
bossbar set rpg:lucifer_boss value 1000
bossbar set rpg:lucifer_boss visible true
function rpg:lufinal/bar/stage {n:1}
function rpg:lucifer_boss/music/1
