execute store result score #nl rpg_lub if entity @e[tag=rpg.lub.leap]
execute if score #nl rpg_lub matches 1.. run return run function rpg:lucifer_boss/p2/qvine/start
scoreboard players set @s rpg_l2_st 3
scoreboard players set @s rpg_l2_t 0
scoreboard players set @s rpg_l2_sk 24
function rpg:lucifer_fight/hold
scoreboard players set @s rpg_dm_cd 50
function rpg:lucifer_p2/play/jungleabomination_summon
