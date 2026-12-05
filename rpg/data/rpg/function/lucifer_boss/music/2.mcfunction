stopsound @a[distance=..96] record rpg:bgm.lucifer1
stopsound @a[distance=..96] record rpg:bgm.lucifer2
execute as @e[tag=rpg.unit,distance=..96] at @s run playsound rpg:bgm.lucifer2 record @s ~ ~ ~ 1 1
scoreboard players set #bgm rpg_lub 1132
