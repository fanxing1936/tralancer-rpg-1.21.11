scoreboard players set #on rpg_luf_life 1
# 毒刺命中：一团绿色毒雾（宏 x,y,z）
$particle minecraft:entity_effect{color:[0.35,0.75,0.25,1.0]} $(x) $(y) $(z) 0.4 0.4 0.4 1 16
$particle minecraft:dust{color:[0.48,0.76,0.29],scale:1.4} $(x) $(y) $(z) 0.4 0.4 0.4 0 10
$playsound minecraft:entity.spider.hurt hostile @a[distance=..48] $(x) $(y) $(z) 0.6 1.5
