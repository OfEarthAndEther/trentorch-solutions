select 
  name,
  score,
  dense_rank() over(order by score desc) as score_rank
  from scores;
