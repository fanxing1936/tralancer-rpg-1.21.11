# 坑底半径 60 格，为站在 48..96 格内的参战者补上原质首杀记分（与 sephira/boss/lucifer 不重复）
execute as @a[tag=rpg.lub.part,distance=48.01..96,gamemode=!spectator] run function rpg:sephira/boss/cr_lucifer
execute as @a[tag=rpg.bg.luc_sacrifice,distance=..96,limit=1] run function rpg:bossgen/lucifer/consume_embers
scoreboard players set #fk_any rpg_bg 0
execute as @a[distance=..96,gamemode=!spectator,scores={rpg_bk_lucifer=1}] run function rpg:bossgen/lucifer/first_kill_glory
execute if score #fk_any rpg_bg matches 1 run function rpg:lucifer_boss/fk/broadcast
