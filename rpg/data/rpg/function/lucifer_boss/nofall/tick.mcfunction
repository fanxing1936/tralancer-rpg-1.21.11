scoreboard players set #nf_any rpg_lub 0
execute as @e[type=minecraft:player,scores={rpg_lub_nf=1..}] run function rpg:lucifer_boss/nofall/step
execute if score #nf_any rpg_lub matches 0 run scoreboard players set #nf_on rpg_lub 0
