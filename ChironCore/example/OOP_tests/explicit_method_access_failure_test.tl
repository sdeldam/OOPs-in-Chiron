class Account [
  balance
  private id
  
  public method deposit(:amount) [
    this.balance = this.balance + :amount
    return this.balance
  ]
  
  private method validateId(:inputId) [
    if this.id == :inputId [
      return 1
    ] else [
      return 0
    ]
  ]
  
  public method setId(:newId) [
    this.id = :newId
  ]
  
  public method checkId(:testId) [
    return this.validateId(:testId)
  ]
]

class Client [
  account
  
  public method setAccount(:acct) [
    this.account = :acct
  ]
  
  public method attemptDirectValidation(:testId) [
    return this.account.validateId(:testId)
  ]
  
  public method attemptPublicMethod(:testId) [
    return this.account.checkId(:testId)
  ]
]

:account = new Account()
:account.balance = 100
:account.setId(12345)

:client = new Client()
:client.setAccount(:account)

:privateMethodResult = :client.attemptDirectValidation(12345)

if :privateMethodResult == 1 [
  forward 100
] else [
  forward 10
]