# 等复活点锚（as 镇中心）：同号的 c 在了 → #s 3、#rpg:town_built
scoreboard players operation #wcur rpg_tw = @s rpg_tw_id
execute if score #wcur rpg_tw matches 0 run return run tag @s remove rpg.tw.wb
scoreboard players set #hc rpg_tw 0
execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s rpg_tw_id = #wcur rpg_tw run scoreboard players set #hc rpg_tw 1
execute if score #hc rpg_tw matches 0 run return 0
tag @s remove rpg.tw.wb
execute if score #wcur rpg_tw matches 1 run return run function rpg:town/w/built {i:1}
execute if score #wcur rpg_tw matches 2 run return run function rpg:town/w/built {i:2}
execute if score #wcur rpg_tw matches 3 run return run function rpg:town/w/built {i:3}
execute if score #wcur rpg_tw matches 4 run return run function rpg:town/w/built {i:4}
execute if score #wcur rpg_tw matches 5 run return run function rpg:town/w/built {i:5}
execute if score #wcur rpg_tw matches 6 run return run function rpg:town/w/built {i:6}
execute if score #wcur rpg_tw matches 7 run return run function rpg:town/w/built {i:7}
execute if score #wcur rpg_tw matches 8 run return run function rpg:town/w/built {i:8}
execute if score #wcur rpg_tw matches 9 run return run function rpg:town/w/built {i:9}
execute if score #wcur rpg_tw matches 10 run return run function rpg:town/w/built {i:10}
execute if score #wcur rpg_tw matches 11 run return run function rpg:town/w/built {i:11}
execute if score #wcur rpg_tw matches 12 run return run function rpg:town/w/built {i:12}
execute if score #wcur rpg_tw matches 13 run return run function rpg:town/w/built {i:13}
execute if score #wcur rpg_tw matches 14 run return run function rpg:town/w/built {i:14}
execute if score #wcur rpg_tw matches 15 run return run function rpg:town/w/built {i:15}
execute if score #wcur rpg_tw matches 16 run return run function rpg:town/w/built {i:16}
execute if score #wcur rpg_tw matches 17 run return run function rpg:town/w/built {i:17}
execute if score #wcur rpg_tw matches 18 run return run function rpg:town/w/built {i:18}
execute if score #wcur rpg_tw matches 19 run return run function rpg:town/w/built {i:19}
execute if score #wcur rpg_tw matches 20 run return run function rpg:town/w/built {i:20}
