# 谁听得到终战的字幕与配音：坑心 160 格内的玩家，加上正在看过场的人
tag @a remove rpg.luf.aud
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run tag @a[distance=..160] add rpg.luf.aud
tag @a[tag=rpg.luf.cut] add rpg.luf.aud
execute unless entity @a[tag=rpg.luf.aud,limit=1] at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tag @a[distance=..200] add rpg.luf.aud
bossbar set rpg:lufinal_zh players @a[tag=rpg.luf.aud]
bossbar set rpg:lufinal_en players @a[tag=rpg.luf.aud]
