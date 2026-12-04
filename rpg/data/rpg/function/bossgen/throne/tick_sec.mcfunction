execute if score #th_lit1 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_1
execute if score #em_hp1 rpg_bg matches 1.. if score #now rpg_bg > #em_exp1 rpg_bg run function rpg:bossgen/throne/ember_expire_1
execute if score #em_hp1 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.1,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_1
execute if score #th_lit2 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_2
execute if score #em_hp2 rpg_bg matches 1.. if score #now rpg_bg > #em_exp2 rpg_bg run function rpg:bossgen/throne/ember_expire_2
execute if score #em_hp2 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.2,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_2
execute if score #th_lit3 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_3
execute if score #em_hp3 rpg_bg matches 1.. if score #now rpg_bg > #em_exp3 rpg_bg run function rpg:bossgen/throne/ember_expire_3
execute if score #em_hp3 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.3,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_3
execute if score #th_lit4 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_4
execute if score #em_hp4 rpg_bg matches 1.. if score #now rpg_bg > #em_exp4 rpg_bg run function rpg:bossgen/throne/ember_expire_4
execute if score #em_hp4 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.4,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_4
execute if score #th_lit5 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_5
execute if score #em_hp5 rpg_bg matches 1.. if score #now rpg_bg > #em_exp5 rpg_bg run function rpg:bossgen/throne/ember_expire_5
execute if score #em_hp5 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.5,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_5
execute if score #th_lit6 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_6
execute if score #em_hp6 rpg_bg matches 1.. if score #now rpg_bg > #em_exp6 rpg_bg run function rpg:bossgen/throne/ember_expire_6
execute if score #em_hp6 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.6,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_6
execute if score #th_lit7 rpg_bg matches 1.. run function rpg:bossgen/throne/lit_sec_7
execute if score #em_hp7 rpg_bg matches 1.. if score #now rpg_bg > #em_exp7 rpg_bg run function rpg:bossgen/throne/ember_expire_7
execute if score #em_hp7 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.throne.7,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function rpg:bossgen/throne/resume_7
