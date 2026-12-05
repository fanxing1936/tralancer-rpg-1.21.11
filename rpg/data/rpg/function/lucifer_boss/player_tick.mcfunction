execute if entity @s[tag=rpg.lub.pend] run function rpg:lucifer_boss/hit/settle
scoreboard players operation @s rpg_lub_dd0 = @s rpg_lub_dd
execute if score @s rpg_lub_ap matches 1.. run scoreboard players remove @s rpg_lub_ap 1
execute if score @s rpg_lub_vm matches 1.. run scoreboard players remove @s rpg_lub_vm 1
execute if score @s rpg_lub_ent matches 1.. run function rpg:lucifer_boss/entangle_tick
