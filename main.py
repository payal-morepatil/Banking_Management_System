from fastapi import  FastAPI, HTTPException, Depends
from schemea import AccountCreate, Transaction, Account_patch

app = FastAPI()

@app.get("/")
def home():
    return {'message':'Welcome to Banking Management System'}

accounts = {}
def get_account_or_404(account_id: int):
    if account_id not in accounts:
        raise HTTPException(status_code=404, detail='Account not found')
    return accounts[account_id]


@app.post("/accounts",status_code=201)
def create_account(account: AccountCreate):
    account_id = len(accounts)+101
    account_data = account.model_dump()
    account_data['account_id'] = account_id
    accounts[account_id] = account_data
    return {
        'message': 'Account created','account': account_data
    }

@app.get('/accounts')
def get_account(account:dict= Depends(get_account_or_404)):
    return list(accounts.values())

@app.post('/accounts/{account_id}/deposit')
def deposit_money(account_id: int, transaction: Transaction):
    if account_id not in accounts:
        raise HTTPException(status_code=404, detail='Account not found')
    accounts[account_id]['balance'] += transaction.amount
    return {
        'message': 'Account deposited','account_id': account_id,
        'balance': accounts[account_id]['balance']
    }

@app.post('/accounts/{account_id}/withdraw')
def withdraw_money(account_id: int, transaction: Transaction):
    if account_id not in accounts:
        raise HTTPException(status_code=404, detail='Account not found')
    if transaction.amount > accounts[account_id]['balance']:
        raise HTTPException(status_code=400, detail='insufficient funds')
    accounts[account_id]['balance'] -= transaction.amount
    return {
        'message': 'Account withdrawn','account_id': account_id,
        'balance': accounts[account_id]['balance']
    }

@app.get('/accounts/{account_id}/balance')
def check_balance(account:dict= Depends(get_account_or_404)):
    return {'account_id':account['account_id'],'balance':account['balance']}

@app.patch ('/accounts/{account_id}/update')
def partical_update_account(data:Account_patch,account:dict=Depends(get_account_or_404)):
    update_data = data.model_dump(exclude_unset=True,exclude_none=True)
    account.update(update_data)
    return {'message': 'Account updated','account': update_data}

@app.put('/accounts/{account_id}/update_put')
def update_account(data:AccountCreate, account:dict=Depends(get_account_or_404)):
    account.update(data.model_dump())
    return {'message': 'Account updated','account':account}