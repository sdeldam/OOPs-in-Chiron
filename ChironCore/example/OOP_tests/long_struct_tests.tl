struct Point [x, y]
struct Rectangle [topLeft, bottomRight]
struct Circle [center, radius]
struct Person [name, age, address]
struct Address [street, city, country]
struct Bag [items, capacity]
struct Shape [type, area, perimeter]
struct Container [data, next]

function createPoint(:x, :y) [
  return new Point(:x, :y)
]

function createRectangle(:x1, :y1, :x2, :y2) [
  :tl = createPoint(:x1, :y1)
  :br = createPoint(:x2, :y2)
  return new Rectangle(:tl, :br)
]

function createCircle(:centerX, :centerY, :radius) [
  :center = createPoint(:centerX, :centerY)
  return new Circle(:center, :radius)
]

function createAddress(:street, :city, :country) [
  return new Address(:street, :city, :country)
]

function createPerson(:name, :age, :street, :city, :country) [
  :address = createAddress(:street, :city, :country)
  return new Person(:name, :age, :address)
]

function createBag(:capacity) [
  return new Bag(0, :capacity)
]

function addToBag(:bag, :items) [
  :bag.items = :bag.items + :items
  return :bag
]

function createLinkedContainer(:data) [
  return new Container(:data, 0)
]

function linkContainers(:c1, :c2) [
  :c1.next = :c2
  return :c1
]

function calculateRectangleArea(:rect) [
  :width = :rect.bottomRight.x - :rect.topLeft.x
  :height = :rect.bottomRight.y - :rect.topLeft.y
  return :width * :height
]

function calculateCircleArea(:circle) [
  :radius = :circle.radius
  return 3 * :radius * :radius
]

function testStructCreation() [
  :p1 = createPoint(10, 20)
  
  if :p1.x == 10 [
    if :p1.y == 20 [
      return 1
    ]
  ]
  return 0
]

function testFieldAccess() [
  :p1 = createPoint(10, 20)
  :x = :p1.x
  :y = :p1.y
  
  if :x == 10 [
    if :y == 20 [
      return 1
    ]
  ]
  return 0
]

function testFieldModification() [
  :p1 = createPoint(10, 20)
  :p1.x = 50
  :p1.y = 60
  
  if :p1.x == 50 [
    if :p1.y == 60 [
      return 1
    ]
  ]
  return 0
]

function testNestedStructs() [
  :r1 = createRectangle(0, 0, 100, 100)
  
  if :r1.topLeft.x == 0 [
    if :r1.topLeft.y == 0 [
      if :r1.bottomRight.x == 100 [
        if :r1.bottomRight.y == 100 [
          return 1
        ]
      ]
    ]
  ]
  return 0
]

function testDeepNesting() [
  :personName = 100
  :personAge = 30
  :streetName = 123
  :cityName = 456
  :countryName = 789
  
  :person = createPerson(:personName, :personAge, :streetName, :cityName, :countryName)
  
  if :person.name == :personName [
    if :person.age == :personAge [
      if :person.address.street == :streetName [
        if :person.address.city == :cityName [
          if :person.address.country == :countryName [
            return 1
          ]
        ]
      ]
    ]
  ]
  return 0
]

function testComplexComputation() [
  :rect = createRectangle(10, 20, 60, 50)
  :area = calculateRectangleArea(:rect)
  :expected = 50 * 30
  if :area == :expected [
    return 1
  ]
  return 0
]

function testStructMutation() [
  :bag = createBag(100)
  
  if :bag.items == 0 [
    if :bag.capacity == 100 [
      :updatedBag = addToBag(:bag, 50)
      if :bag.items == 50 [
        if :updatedBag.items == 50 [
          return 1
        ]
      ]
    ]
  ]
  return 0
]

function testLinkedStructs() [
  :c1 = createLinkedContainer(10)
  :c2 = createLinkedContainer(20)
  :c3 = createLinkedContainer(30)
  
  :linked1 = linkContainers(:c1, :c2)
  :linked2 = linkContainers(:c2, :c3)
  
  if :c1.data == 10 [
    if :c1.next.data == 20 [
      if :c1.next.next.data == 30 [
        return 1
      ]
    ]
  ]
  return 0
]

function testMultipleStructTypes() [
  :p = createPoint(10, 20)
  :c = createCircle(10, 20, 30)
  
  if :p.x == :c.center.x [
    if :p.y == :c.center.y [
      if :c.radius == 30 [
        return 1
      ]
    ]
  ]
  return 0
]

function drawResult(:result, :posY) [
  if :result == 1 [
    penup
    goto(-200, :posY)
    pendown
    forward 20
    penup
  ] else [
    penup
    goto(-150, :posY)
    pendown
    forward 20
    penup
  ]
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

:test1 = testStructCreation()
if :test1 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test2 = testFieldAccess()
if :test2 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test3 = testFieldModification()
if :test3 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test4 = testNestedStructs()
if :test4 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test5 = testDeepNesting()
if :test5 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test6 = testComplexComputation()
if :test6 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test7 = testStructMutation()
if :test7 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test8 = testLinkedStructs()
if :test8 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:test9 = testMultipleStructTypes()
if :test9 == 1 [
  :passed = :passed + 1
  drawResult(1, 150 - :passed * 15)
] else [
  :failed = :failed + 1
  drawResult(0, 150 - :failed * 15)
]

:total = :passed + :failed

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