$data modify storage rpg:arts p$(id).t set from storage rpg:arts p$(id).main
$data modify storage rpg:arts p$(id).main set from storage rpg:arts p$(id).off
$data modify storage rpg:arts p$(id).off set from storage rpg:arts p$(id).t
$data remove storage rpg:arts p$(id).t
