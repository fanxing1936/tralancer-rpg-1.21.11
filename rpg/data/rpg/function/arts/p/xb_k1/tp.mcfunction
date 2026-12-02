tp @a[tag=rpg.art.me,limit=1] ~ ~ ~
scoreboard players set #rg_ok rpg_art 2
effect give @a[tag=rpg.art.me,limit=1] minecraft:slow_falling 2 0 true
particle minecraft:cloud ~ ~0.5 ~ 0.3 0.3 0.3 0.02 6
playsound minecraft:entity.fishing_bobber.retrieve player @a[distance=..16] ~ ~ ~ 1 0.8
