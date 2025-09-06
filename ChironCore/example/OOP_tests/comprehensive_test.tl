function add(:a, :b) [
  return :a + :b
]

function subtract(:a, :b) [
  return :a - :b
]

function multiply(:a, :b) [
  return :a * :b
]

function divide(:a, :b) [
  return :a / :b
]

function calculate(:x, :y) [
  :sum = add(:x, :y)
  :difference = subtract(:x, :y)
  :product = multiply(:x, :y)
  :quotient = divide(:x, :y)
  
  return add(multiply(:sum, :difference), subtract(:product, :quotient))
]

function factorial(:n) [
  if :n <= 1 [
    return 1
  ] else [
    :nminus1 = subtract(:n, 1)
    :factnminus1 = factorial(:nminus1)
    return multiply(:n, :factnminus1)
  ]
]

function testshadow(:param) [
  :globalvar = :param * 2
  return :globalvar
]

function absdiff(:a, :b) [
  if :a > :b [
    return subtract(:a, :b)
  ] else [
    return subtract(:b, :a)
  ]
]

function drawsquare(:size) [
  repeat 4 [
    forward :size
    right 90
  ]
  return :size
]

function drawtriangle(:size) [
  repeat 3 [
    forward :size
    right 120
  ]
  return :size
]

function drawpattern(:size, :iterations) [
  :result = 0
  pendown
  
  repeat :iterations [
    :currentsize = divide(:size, :iterations)
    :squaresize = drawsquare(:currentsize)
    right 45
    :trianglesize = drawtriangle(:currentsize)
    left 45
    
    :result = add(:result, add(:squaresize, :trianglesize))
  ]
  
  return :result
]

:passed = 0
:failed = 0

penup
goto(-200, 180)
pendown
forward 20
penup

goto(-150, 180)
pendown
forward 20
penup

:result1 = add(10, 5)
if :result1 == 15 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:result2 = subtract(10, 5)
if :result2 == 5 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:result3 = multiply(10, 5)
if :result3 == 50 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:result4 = divide(10, 5)
if :result4 == 2 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:complexresult = calculate(10, 5)
if :complexresult == 123 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:fact5 = factorial(5)
if :fact5 == 120 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:globalvar = 100
:shadowresult = testshadow(5)
if :shadowresult == 10 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

if :globalvar == 100 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:diff1 = absdiff(10, 20)
if :diff1 == 10 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:diff2 = absdiff(30, 15)
if :diff2 == 15 [
  :passed = :passed + 1
  goto(-200, 150 - :passed * 15)
  pendown
  forward 20
  penup
] else [
  :failed = :failed + 1
  goto(-150, 150 - :failed * 15)
  pendown
  forward 20
  penup
]

:patternsize = add(:complexresult, :fact5)
:patterniterations = add(:diff1, :diff2)

:finalresult = drawpattern(:patternsize, :patterniterations)

penup
goto(0, :finalresult)
pendown
right 360

goto(-200, -150)
pendown
forward :passed * 5
penup

goto(-150, -150)
pendown
forward :failed * 5
penup

goto(0, 0)
