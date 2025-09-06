class Dog [
  breed
  
  method makeSound() [
    return 1
  ]
]

:dog = new Dog()
:dog.breed = 10
:sound = :dog.makeSound()

if :sound == 1 [
  forward 100
] else [
  forward 10
]
