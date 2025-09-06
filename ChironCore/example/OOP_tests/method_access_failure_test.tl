class Account [
  balance
  private id
  
  method deposit(:amount) [
    this.balance = this.balance + :amount
    return this.balance
  ]
  
  method validateId(:inputId) [
    if this.id == :inputId [
      return 1
    ] else [
      return 0
    ]
  ]
  
  method setId(:newId) [
    this.id = :newId
  ]
  
  method checkId(:testId) [
    return this.validateId(:testId)
  ]
]

class Client [
  account
  
  method setAccount(:acct) [
    this.account = :acct
  ]
  
  method attemptDirectValidation(:testId) [
    return this.account.validateId(:testId)
  ]
]

:account = new Account()
:account.balance = 100
:account.setId(12345)

:client = new Client()
:client.setAccount(:account)

:directValidate = :client.attemptDirectValidation(12345)

if :directValidate == 1 [
  forward 100
] else [
  forward 10
]