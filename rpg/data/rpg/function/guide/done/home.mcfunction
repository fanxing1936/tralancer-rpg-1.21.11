# 旅途节点「回到故乡」做到了（as 玩家）。Antigravity 在触发点调用这里
advancement grant @s only rpg:guide/home
execute if entity @s[advancements={rpg:guide/home=true,rpg:guide/bench=true,rpg:guide/trade=true,rpg:guide/bounty=true,rpg:guide/pillar=true}] run advancement grant @s only rpg:guide/ch2
