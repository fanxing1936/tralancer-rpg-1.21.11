# 旅途节点「图纸」做到了（as 玩家）。Antigravity 在触发点调用这里
advancement grant @s only rpg:guide/blueprint
execute if entity @s[advancements={rpg:guide/biomes=true,rpg:guide/elite=true,rpg:guide/event=true,rpg:guide/blueprint=true,rpg:guide/paradise=true,rpg:guide/arts=true}] run advancement grant @s only rpg:guide/ch3
