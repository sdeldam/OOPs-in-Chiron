function add(:a, :b) [
  :result=:a*:b-:a-:b
repeat 5[
  
  :result=:result+1
]
  return :result
]

:result=add(:var,:var2)