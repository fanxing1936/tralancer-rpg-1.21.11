scoreboard players set #on rpg_luf_life 1
# 第 7 颗罪果落到 (x,z)（宏）：从树冠的高度落下（12 刻），着地炸开
kill @e[tag=rpg.luf.fr7]
kill @e[tag=rpg.luf.frh7]
$summon minecraft:text_display $(x) -39.4 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#E6A23C"},background:0,billboard:"center",brightness:{sky:15,block:15},view_range:4f,transformation:{translation:[0f,9f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 12
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 17
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
schedule function rpg:lufinal/fruit/land/7 12t append
$data modify storage rpg:lufinal land7 set value {x:$(x),z:$(z)}
