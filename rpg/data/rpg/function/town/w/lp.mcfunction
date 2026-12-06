# 补铺（as/at 镇中心，每秒）：先前没加载的土径格，一次最多 300 格
scoreboard players set #var rpg_tw 0
execute if data entity @s {data:{v:"s"}} run scoreboard players set #var rpg_tw 1
execute if data entity @s {data:{v:"d"}} run scoreboard players set #var rpg_tw 2
execute store result score #ln rpg_tw run data get entity @s data.late
execute if score #ln rpg_tw matches 301.. run scoreboard players set #ln rpg_tw 300
function rpg:town/w/lp1
