with numbered as (
	select *, ROW_NUMBER() OVER (partition by player order by game_date) as career_game
	from games
)

select player, count(*) as games,
round(AVG(pts), 1) as ppg, 
round(avg(reb), 1) as reb, 
round(avg(ast), 1) as ast,
round(avg(blk), 1) as blk,
round(avg(tov), 1) as tov

from numbered
where career_game <= (select count(*) as games_played
from games 
where player = 'Cooper Flagg')
group by player;