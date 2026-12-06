# 撒旦：生成载体并穿上模型（at 生成点）。逻辑之后给它打 rig 标签、每刻 tp。由 add_lufinal_models.py 生成。
summon minecraft:vindicator ~ ~ ~ {Tags:["rpg.luf.model","rpg.lsh.new"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",attributes:[{id:"minecraft:scale",base:0.0625f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
execute as @e[type=minecraft:vindicator,tag=rpg.lsh.new,limit=1,sort=nearest] at @s run function rpg:satan_heart/dress
