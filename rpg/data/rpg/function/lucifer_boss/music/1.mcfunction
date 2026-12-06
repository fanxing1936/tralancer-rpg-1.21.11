execute if score #bgm_keep rpg_lufinal matches 1.. run scoreboard players set #bgm rpg_lub 2127
execute if score #bgm_keep rpg_lufinal matches 1.. run return run scoreboard players set #bgm_keep rpg_lufinal 0
stopsound @a[distance=..96] record rpg:bgm.lucifer1
stopsound @a[distance=..96] record rpg:bgm.lucifer2
execute as @e[tag=rpg.unit,distance=..96] at @s run playsound rpg:bgm.lucifer1 record @s ~ ~ ~ 1 1
scoreboard players set #bgm rpg_lub 2177
