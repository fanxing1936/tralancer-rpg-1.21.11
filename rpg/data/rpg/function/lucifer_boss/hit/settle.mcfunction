tag @s remove rpg.lub.pend
scoreboard players operation #dd rpg_lub = @s rpg_lub_dd
scoreboard players operation #dd rpg_lub -= @s rpg_lub_dd0
execute if score #dd rpg_lub matches ..0 run return 0
scoreboard players operation #v rpg_lub = @s rpg_lub_v
execute if score #v rpg_lub matches ..99 as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run return run function rpg:lucifer_boss/hit/refund
execute if score #v rpg_lub matches 101.. as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/hit/extra
