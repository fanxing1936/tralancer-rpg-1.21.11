# 旅途节点「洗炼与镶嵌」做到了（as 玩家）。Antigravity 在触发点调用这里
advancement grant @s only rpg:guide/refine
execute if entity @s[advancements={rpg:guide/onboard=true,rpg:guide/prologue=true,rpg:guide/smelt=true,rpg:guide/refine=true,rpg:guide/tier1=true}] run advancement grant @s only rpg:guide/ch1
