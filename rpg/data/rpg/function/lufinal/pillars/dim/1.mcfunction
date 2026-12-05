execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil1] run data modify entity @s text.color set value "#5FD68C"
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil1] run data merge entity @s {start_interpolation:0,interpolation_duration:8,transformation:{scale:[2.25f,2.25f,2.25f]}}
