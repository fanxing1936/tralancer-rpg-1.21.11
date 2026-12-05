scoreboard players set @s rpg_lub_cd 80
scoreboard players add #s3_rot rpg_lub 1
execute if score #s3_rot rpg_lub matches 4.. run scoreboard players set #s3_rot rpg_lub 0
execute if score #s3_rot rpg_lub matches 0 run return run function rpg:lucifer_boss/p3/rift/start
execute if score #s3_rot rpg_lub matches 1 run return run function rpg:lucifer_boss/p3/blink/start
execute if score #s3_rot rpg_lub matches 2 run return run function rpg:lucifer_boss/p3/corrupt/start
function rpg:lucifer_boss/p3/truth/start
