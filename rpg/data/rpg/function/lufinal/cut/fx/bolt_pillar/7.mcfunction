scoreboard players set #on rpg_luf_life 1
summon minecraft:text_display ~-14.07 ~8 ~-11.22 {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#B8322A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:12f,transformation:{translation:[0f,4.8f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,12f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 10
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 12
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:entity.lightning_bolt.thunder master @a[distance=..240] ~-14.07 ~8 ~-11.22 1.5 0.8
