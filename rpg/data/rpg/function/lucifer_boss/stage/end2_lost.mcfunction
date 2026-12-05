function rpg:lucifer_boss/clear_stage2_subs
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run function rpg:lucifer_boss/clear_unit
scoreboard players set #stage rpg_lub 20
bossbar set rpg:lucifer_boss value 0
stopsound @a record rpg:bgm.lucifer1
stopsound @a record rpg:bgm.lucifer2
function rpg:lufinal/cut/play {id:"B"}
