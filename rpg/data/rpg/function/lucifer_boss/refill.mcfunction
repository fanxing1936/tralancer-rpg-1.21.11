attribute @s minecraft:max_health base set 1000
data merge entity @s {Health:1000f}
scoreboard players set @s rpg_lub_v 10000
scoreboard players set @s rpg_lub_h 1000
item replace entity @s weapon.offhand with minecraft:paper[minecraft:death_protection={},minecraft:item_model="rpg:empty"]
