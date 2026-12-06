# execute if function rpg:town/w/near：执行位置在某座镇 ±160 格以内
scoreboard players set #near rpg_tw 0
execute summon minecraft:marker run function rpg:town/w/near_m
return run scoreboard players get #near rpg_tw
