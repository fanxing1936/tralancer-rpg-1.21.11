scoreboard players set #on rpg_luf_life 1
# 虚空池半径设为 r（宏 r，4–12）：池面贴花放大，边缘一圈裂纹外扩
execute unless entity @e[tag=rpg.luf.pool,limit=1] at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/fx/pool/make
$data modify storage rpg:lufinal m set value {d:$(r)}
execute store result score #d rpg_lufinal run data get storage rpg:lufinal m.d 2
execute store result storage rpg:lufinal m.d int 1 run scoreboard players get #d rpg_lufinal
scoreboard players add #d rpg_lufinal 3
execute store result storage rpg:lufinal m.e int 1 run scoreboard players get #d rpg_lufinal
function rpg:lufinal/fx/pool/size with storage rpg:lufinal m
