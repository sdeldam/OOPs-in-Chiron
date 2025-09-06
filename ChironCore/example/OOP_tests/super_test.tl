class Animal [
  name
  value
  
  method getValue() [
    return this.value
  ]
  
  method getName() [
    return this.name
  ]
  
  method setName(:n) [
    this.name = :n
  ]
  
  method setValue(:v) [
    this.value = :v
  ]
]

class Dog extends Animal [
  breed
  
  method setBreed(:b) [
    this.breed = :b
  ]
  
  method getBreed() [
    return this.breed
  ]
  
  method getValue() [
    return 200
  ]
  
  method getParentValue() [
    return super.getValue()
  ]
  
  method getNameAndValue() [
    :name = this.getName()
    :parentValue = super.getValue()
    return :name + :parentValue
  ]
]

:animal = new Animal()
:animal.setName(1000)
:animal.setValue(100)
:animalValue = :animal.getValue()

:dog = new Dog()
:dog.setName(500)
:dog.setValue(150)
:dog.setBreed(50)
:dogValue = :dog.getValue()
:dogParentValue = :dog.getParentValue()

if :animalValue == 100 && :dogValue == 200 && :dogParentValue == 150 [
  forward 100
] else [
  forward 10
]