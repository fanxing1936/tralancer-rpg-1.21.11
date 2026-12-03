# 旅途节点「真名」做到了（as 玩家）。Antigravity 在触发点调用这里
advancement grant @s only rpg:guide/truename
execute if entity @s[advancements={rpg:guide/force=true,rpg:guide/truename=true,rpg:guide/verdict=true,rpg:guide/pact=true,rpg:guide/taint=true}] run advancement grant @s only rpg:guide/ch4
