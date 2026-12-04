execute if score #st_jacques rpg_bg matches 1.. run return 0
execute as @a[distance=..28,scores={rpg_ob=100},gamemode=!spectator,limit=1,sort=nearest] run function rpg:bossgen/jacques/lair_check_player
