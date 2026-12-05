scoreboard players set #on rpg_luf_life 1
# 地面预警圈（宏 x,z,r,t）：半径 r、t 刻，颜色按阶段
$data modify storage rpg:lufinal m set value {x:$(x),z:$(z),d:$(r),t:$(t)}
execute store result score #d rpg_lufinal run data get storage rpg:lufinal m.d 2
execute store result storage rpg:lufinal m.d int 1 run scoreboard players get #d rpg_lufinal
function rpg:lufinal/fx/warn_circle_at with storage rpg:lufinal m
