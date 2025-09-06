class Vehicle [
  speed
  
  public method setSpeed(:s) [
    this.speed = :s
  ]
  
  public method getSpeed() [
    return this.speed
  ]
  
  private method calculateFuel() [
    return this.speed * 5
  ]
  
  public method getFuelConsumption() [
    return this.calculateFuel()
  ]
]

class Car extends Vehicle [
  model
  
  public method setModel(:m) [
    this.model = :m
  ]
  
  public method getModel() [
    return this.model
  ]
  
  public method tryAccessParentPrivate() [
    return this.calculateFuel()
  ]
]

:vehicle = new Vehicle()
:vehicle.setSpeed(60)
:fuelConsumption = :vehicle.getFuelConsumption()

:car = new Car()
:car.setSpeed(100)
:car.setModel(5)
:carFuel = :car.tryAccessParentPrivate()

if :carFuel == 500 [
  forward 100
] else [
  forward 10
]