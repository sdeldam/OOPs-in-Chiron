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
  if :b == 0 [
    return 0
  ]
  return :a / :b
]

function calculate(:x, :y) [
  :sum = add(:x, :y)
  :diff = subtract(:x, :y)
  :prod = multiply(:x, :y)
  :quot = divide(:x, :y)
  
  return add(:sum, add(:diff, add(:prod, :quot)))
]

function factorial(:n) [
  if :n <= 1 [
    return 1
  ] else [
    :nm1 = subtract(:n, 1)
    :fnm1 = factorial(:nm1)
    return multiply(:n, :fnm1)
  ]
]

function fibonacci(:n) [
  if :n <= 0 [
    return 0
  ]
  
  if :n == 1 [
    return 1
  ]
  
  :n1 = subtract(:n, 1)
  :n2 = subtract(:n, 2)
  :fib1 = fibonacci(:n1)
  :fib2 = fibonacci(:n2)
  
  return add(:fib1, :fib2)
]

function getAnswer() [
  return 42
]

function drawSquare(:size) [
  repeat 4 [
    forward :size
    right 90
  ]
]

function testScope(:param) [
  :localVar = :param * 2
  :globalVar = 200
  return :localVar
]

function defaultParams(:a, :b) [
  if :a == 0 [
    :a = 5
  ]
  if :b == 0 [
    :b = 10
  ]
  return add(:a, :b)
]

function indirectReturn(:x) [
  return getAnswer()
]

function modifyParam(:x) [
  :x = :x * 2
  return :x
]

:passed = 0
:failed = 0
:globalVar = 100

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

:result2 = calculate(10, 5)
:expected2 = add(add(add(15, 5), 50), 2)
if :result2 == 72 [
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

:result3 = factorial(5)
if :result3 == 120 [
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

:result4 = fibonacci(6)
if :result4 == 8 [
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

:result5 = getAnswer()
if :result5 == 42 [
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

:testLocVar = testScope(5)
if :testLocVar == 10 [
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

if :globalVar == 100 [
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

:result8 = defaultParams(0, 0)
if :result8 == 15 [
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

:result9 = indirectReturn(10)
if :result9 == 42 [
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

:param10 = 7
:result10 = modifyParam(:param10)
if :result10 == 14 && :param10 == 7 [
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

:total = add(:passed, :failed)

goto(-200, -150)
pendown
forward :passed * 10
penup

goto(-150, -150)
pendown
forward :failed * 10
penup

if :failed == 0 [
  penup
  goto(0, 0)
  pendown
  repeat 36 [
    forward 100
    right 170
  ]
]

goto(0, 0)