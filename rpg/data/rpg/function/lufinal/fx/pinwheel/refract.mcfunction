scoreboard players set #on rpg_luf_life 1
# 能量弹打中水晶折射（宏 x,y,z）
$summon minecraft:text_display $(x) $(y) $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 8
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 10
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$playsound minecraft:block.amethyst_block.hit hostile @a[distance=..64] $(x) $(y) $(z) 1.5 1.8
