execute store result score #nw rpg_lub if entity @e[tag=rpg.lub.whisp]
execute if score #nw rpg_lub matches 3.. run return run function rpg:lucifer_boss/p2/seed/start
scoreboard players set @s rpg_l2_st 3
scoreboard players set @s rpg_l2_t 0
scoreboard players set @s rpg_l2_sk 23
function rpg:lucifer_fight/hold
scoreboard players set @s rpg_dm_cd 50
function rpg:lucifer_p2/play/jungleabomination_summon
