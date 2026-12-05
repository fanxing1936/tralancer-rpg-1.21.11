function rpg:lucifer_boss/p2/fruit/draw
scoreboard players operation #ripe_lord rpg_lub = #f_pick rpg_lub
scoreboard players set #ripe_t rpg_lub 160
execute store result storage rpg:lub_m m.lord int 1 run scoreboard players get #ripe_lord rpg_lub
function rpg:lufinal/fruit/ripen with storage rpg:lub_m m
execute as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..96] run function rpg:lufinal/say/u08 with storage rpg:lub_m m
function rpg:lucifer_boss/vo/l07
# 生成可受击的罪果跟随碰撞体（支持近战与弓箭，3 下打掉）
kill @e[tag=rpg.lub.fruit_hit]
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] positioned ~2.5 ~3.5 ~ run summon minecraft:slime ~ ~ ~ {Size:2,NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:100f,Tags:["rpg.lub.fruit_hit","rpg.lub.mob"],attributes:[{id:"minecraft:max_health",base:100f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}
scoreboard players operation @e[tag=rpg.lub.fruit_hit] rpg_luf_lord = #ripe_lord rpg_lub
scoreboard players set @e[tag=rpg.lub.fruit_hit] rpg_lub_hp 0
