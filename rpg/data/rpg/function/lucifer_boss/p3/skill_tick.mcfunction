scoreboard players add @s rpg_lub_t 1
execute if score @s rpg_lub_sk matches 31 run return run function rpg:lucifer_boss/p3/pounce/tick
execute if score @s rpg_lub_sk matches 32 run return run function rpg:lucifer_boss/p3/rift/tick
execute if score @s rpg_lub_sk matches 33 run return run function rpg:lucifer_boss/p3/blink/tick
execute if score @s rpg_lub_sk matches 34 run return run function rpg:lucifer_boss/p3/corrupt/tick
execute if score @s rpg_lub_sk matches 35 run return run function rpg:lucifer_boss/p3/duet/tick
execute if score @s rpg_lub_sk matches 36 run return run function rpg:lucifer_boss/p3/truth/tick
function rpg:lucifer_boss/p3/free
