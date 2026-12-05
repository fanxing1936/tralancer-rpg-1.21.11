scoreboard players operation #m rpg_lub = #tick rpg_lub
scoreboard players set #k rpg_lub 20
scoreboard players operation #m rpg_lub %= #k rpg_lub
execute if score #m rpg_lub matches 0 run function rpg:lucifer_boss/p4/pool/dmg_tick
execute if entity @e[type=minecraft:marker,tag=rpg.lub.vorb,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.vorb] at @s run function rpg:lucifer_boss/p4/spew/orb_tick
execute if entity @e[type=minecraft:marker,tag=rpg.lub.vslug,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.vslug] at @s run function rpg:lucifer_boss/p4/spew/slug_tick
execute if entity @e[type=minecraft:marker,tag=rpg.lub.puddle,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.puddle] at @s run function rpg:lucifer_boss/puddle/tick_one
execute if entity @e[type=minecraft:marker,tag=rpg.lub.pboom,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.pboom] at @s run function rpg:lucifer_boss/p4/pull/boom_tick
execute if entity @e[tag=rpg.lub.bolt,limit=1] as @e[tag=rpg.lub.bolt] at @s run function rpg:lucifer_boss/p4/pinwheel/bolt_tick
