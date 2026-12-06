# as 这个锚点：同镇别的锚点临时改成 -1 号，#rpg:town_built 就只在它这里放人；放完改回来
scoreboard players operation #built rpg_tw = @s rpg_tw_id
tag @s add rpg.tw.lone
execute as @e[type=minecraft:marker,tag=rpg.tw.a,tag=!rpg.tw.lone] if score @s rpg_tw_id = #built rpg_tw run tag @s add rpg.tw.hide
scoreboard players set @e[type=minecraft:marker,tag=rpg.tw.hide] rpg_tw_id -1
function #rpg:town_built
scoreboard players operation @e[type=minecraft:marker,tag=rpg.tw.hide] rpg_tw_id = #built rpg_tw
tag @e[type=minecraft:marker,tag=rpg.tw.hide] remove rpg.tw.hide
tag @s remove rpg.tw.lone
