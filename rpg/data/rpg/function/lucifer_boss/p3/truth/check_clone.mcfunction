# 兜底检测非玩家/范围伤害命中分身
execute store result score #ht rpg_lub run data get entity @s HurtTime 1
execute if score #ht rpg_lub matches ..0 run return 0
execute as @e[tag=rpg.unit.f,distance=..8,limit=1,sort=nearest] run function rpg:lucifer_boss/p3/truth/recoil_dmg
function rpg:lucifer_boss/p3/truth/pop_one
