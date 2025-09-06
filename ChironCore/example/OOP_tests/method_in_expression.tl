class Point [
  x
  y
  method getX() [
    return this.x
  ]
  method getY() [
    return this.y
  ]
  method sum() [
    return this.x + this.y
  ]
]

function createPoint(:x, :y) [
  :point = new Point()
  :point.x = :x
  :point.y = :y
  return :point
]

:p = createPoint(30, 40)

:sum = :p.sum()

if :sum == 70 [
  forward 100
] else [
  forward 10
]