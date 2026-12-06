# as 种子 at 镇中心：每栋房子的 marker 都加载了（或等了 10 秒）就激活；房子各自等自己那块区块
execute if score #busy rpg_tw matches 1.. run return 0
function rpg:town/w/try2
