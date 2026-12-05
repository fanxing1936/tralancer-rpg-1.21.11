# 3 下打掉：取消罪果招式，并让知善恶树硬直 2 秒（40 刻）
execute store result storage rpg:lub_m m.lord int 1 run scoreboard players get #ripe_lord rpg_lub
function rpg:lufinal/fruit/burst with storage rpg:lub_m m
scoreboard players set #ripe_lord rpg_lub 0
scoreboard players set #ripe_t rpg_lub 0
scoreboard players set #fruit_t rpg_lub 500
kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/p2/stagger
execute if score #fbag rpg_lub matches ..0 run function rpg:lucifer_boss/p2/fruit/regrow
tp @s ~ -256 ~
kill @s
