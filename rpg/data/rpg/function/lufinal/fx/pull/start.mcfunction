scoreboard players set #on rpg_luf_life 1
# 虚空拉扯开始：全场的流线往坑心收（tick 里每 4 刻放一圈）
scoreboard players set #pull rpg_lufinal 1
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run playsound minecraft:block.portal.ambient hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.5
