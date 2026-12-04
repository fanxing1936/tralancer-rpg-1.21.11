execute as @a[tag=!rpg.gd.h_init] run function rpg:guide/hooks/init_player
execute as @a[tag=rpg.gd.just_died,gamemode=!spectator] run function rpg:guide/hooks/check_respawn
execute as @a[tag=rpg.gd.keys_pend,tag=!rpg.tw.wait,tag=!rpg.ob,scores={rpg_ob=100},gamemode=!spectator] run function rpg:guide/hooks/keys_tick
scoreboard players add #hs rpg_gd 1
execute if score #hs rpg_gd matches 4.. run function rpg:guide/hooks/sync_all
