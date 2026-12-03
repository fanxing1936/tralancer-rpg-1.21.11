scoreboard players set #t rpg_gd 0
# 新玩家（开局走完、原质 2 阶以下）默认开；打开开关的人一直开；关掉的人不提
execute as @a[tag=rpg.gd.goal_on,gamemode=!spectator] run function rpg:guide/goal
execute as @a[tag=!rpg.gd.goal_on,tag=!rpg.gd.goal_off,scores={rpg_ob=100,rpg_sef=..2},gamemode=!spectator] run function rpg:guide/goal
