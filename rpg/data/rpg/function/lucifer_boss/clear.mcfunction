function rpg:lucifer_boss/clear_stage2_subs
function rpg:lucifer_boss/clear_stage3_subs
function rpg:lucifer_boss/clear_stage4_subs
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.rig] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.unit] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.fly] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.mite] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.mob] run function rpg:lucifer_boss/clear_unit
kill @e[type=minecraft:marker,tag=rpg.lub.star]
kill @e[type=minecraft:marker,tag=rpg.lub.savepos]
kill @e[type=minecraft:marker,tag=rpg.lub.center]
function rpg:lufinal/pillars/clear
execute as @e[type=minecraft:player] run function rpg:lucifer_boss/clear_player
bossbar set rpg:lucifer_boss visible false
bossbar set rpg:lucifer_boss players
stopsound @a record rpg:bgm.lucifer1
stopsound @a record rpg:bgm.lucifer2
scoreboard players set #fight rpg_lub 0
scoreboard players set #stage rpg_lub 0
scoreboard players set #empty rpg_lub 0
scoreboard players set #wipe_t rpg_lub 0
scoreboard players set #had_player rpg_lub 0
scoreboard players set #tick rpg_lub 0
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
scoreboard players set #pool_r rpg_lub 0
scoreboard players set #pull_n rpg_lub 0
scoreboard players set #enraged rpg_lub 0
scoreboard players set #sins_one_done rpg_lub 0
