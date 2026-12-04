execute as @a[tag=rpg.bg.luc_sacrifice,distance=..64,limit=1] run function rpg:bossgen/lucifer/consume_embers
execute as @a[distance=..48,gamemode=!spectator,scores={rpg_bk_lucifer=1}] run function rpg:bossgen/lucifer/first_kill_glory
