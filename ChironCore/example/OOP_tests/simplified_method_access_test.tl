class Animal [
  name
  private secret
  
  public method setName(:n) [
    this.name = :n
  ]
  
  public method getName() [
    return this.name
  ]
  
  private method setSecret(:s) [
    this.secret = :s
  ]
  
  private method getSecret() [
    return this.secret
  ]
  
  public method initializeSecret(:s) [
    this.setSecret(:s)
    return this.getSecret()
  ]
]

class Dog extends Animal [
  breed
  
  public method setBreed(:b) [
    this.breed = :b
  ]
  
  public method getBreed() [
    return this.breed
  ]
  
  public method setNameAndBreed(:n, :b) [
    this.setName(:n)
    this.setBreed(:b)
  ]
]

:animal = new Animal()
:animal.setName(555)
:secretVal = :animal.initializeSecret(99)

:dog = new Dog()
:dog.setNameAndBreed(777, 888)
:dogName = :dog.getName()
:dogBreed = :dog.getBreed()

if :secretVal == 99 && :dogName == 777 && :dogBreed == 888 [
  forward 200
] else [
  forward 10
]