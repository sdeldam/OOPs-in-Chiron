class Animal [
  name
  method makeSound() [
    return 0
  ]
  method getName() [
    return this.name
  ]
]

class Dog extends Animal [
  breed
  method getBreed() [
    return this.breed
  ]
  method getInfo() [
    :n = this.getName()
    :b = this.getBreed()
    return :n * 1000 + :b
  ]
]

class Cat extends Animal [
  color
  method makeSound() [
    return 2
  ]
  method getColor() [
    return this.color
  ]
]

function test() [
  :d = new Dog()
  :d.name = 5
  :d.breed = 10
  
  :result1 = :d.makeSound()
  
  if :result1 == 1 [
    return 1
  ] else [
    return 0
  ]
]

:testResult = test()

if :testResult == 1 [
  forward 100
] else [
  forward 10
]
