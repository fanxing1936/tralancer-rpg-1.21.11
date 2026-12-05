execute as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..2.2,limit=1,sort=nearest] at @s run function rpg:lucifer_boss/p3/apple/grant
kill @e[type=minecraft:item,tag=rpg.lub.apple_it,distance=..3]
kill @s
