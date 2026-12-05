function rpg:lucifer_boss/clear_stage4_subs
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.rig] run function rpg:lucifer_boss/clear_unit
scoreboard players set #stage rpg_lub 40
bossbar set rpg:lucifer_boss value 0
function rpg:lufinal/cut/play {id:"D"}
