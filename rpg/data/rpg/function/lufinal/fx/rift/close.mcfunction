scoreboard players set #on rpg_luf_life 1
# 第 id 道裂隙向内塌缩（宏 id）
$execute as @e[tag=rpg.luf.rift$(id)] run data merge entity @s {start_interpolation:0,interpolation_duration:8,transformation:{scale:[0.02f,6f,0.02f]}}
$scoreboard players set @e[tag=rpg.luf.rift$(id)] rpg_luf_life 10
$scoreboard players set @e[tag=rpg.luf.rift$(id)] rpg_luf_kd 0
$execute at @e[tag=rpg.luf.rift$(id),limit=1] run particle minecraft:portal ~ ~2.5 ~ 0.3 2 0.3 1.5 60 force @a[distance=..96]
$execute at @e[tag=rpg.luf.rift$(id),limit=1] run playsound minecraft:block.portal.trigger hostile @a[distance=..96] ~ ~ ~ 0.4 2
