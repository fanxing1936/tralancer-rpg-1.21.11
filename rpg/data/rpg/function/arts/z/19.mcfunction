particle minecraft:crit ~ ~1.2 ~ 0.1 0.1 0.1 0 2
execute if entity @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..16] run playsound minecraft:item.crossbow.shoot player @a[distance=..16] ~ ~ ~ 0.6 1.5
execute positioned ~ ~1.2 ~ facing entity @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..16,sort=nearest,limit=1] eyes run function rpg:arts/p/xb_h2/go
