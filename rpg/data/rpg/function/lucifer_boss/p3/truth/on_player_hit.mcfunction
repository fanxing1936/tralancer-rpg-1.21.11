advancement revoke @s only rpg:lucifer_boss/hit_clone
# 反伤 6 并炸开最近被打中的虚妄分身
function rpg:lucifer_boss/hit/deal {a:6,t:"minecraft:magic"}
execute as @e[tag=rpg.lub.clone_hit,distance=..16,limit=1,sort=nearest] at @s run function rpg:lucifer_boss/p3/truth/pop_one
