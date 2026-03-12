from fastapi import FastAPI, Body

app = FastAPI()

accounts = []
next_account_id = 1

@app.get("/")
def home(): 
    return {"message": "Bonjour, banque API"}

@app.get("/accounts")
def get_accounts(): 
    return accounts
    
@app.post("/accounts")
def create_account(name: str = Body(...), balance: float = Body(...)): 
    
    global next_account_id
    
    account = {
        "id": next_account_id,
        "name": name, 
        "balance": balance
    }
    
    accounts.append(account)
    
    next_account_id += 1
    
    return account

@app.get("/accounts/{account_id}")
def get_account(account_id: int):
    
    for account in accounts: 
        if account["id"] == account_id: 
            return account
            
    return {"error": "Account not found"}

@app.post("/deposit")
def deposit(account_id: int = Body(...), amount: float = Body(...)):
    
    for account in accounts: 
        if account["id"] == account_id: 
            account["balance"] += amount
            return account
    
    return {"error": "Account not found"}
    
@app.post("/withdraw")
def withdraw(account_id: int = Body(...), amount: float = Body(...)): 
    
    for account in accounts: 
        
        if account["id"] == account_id: 
            if account["balance"] < amount:
                return {"error": "Insufficient funds"}
            account["balance"] -= amount
            return account
    return {"error": "Account not found"}

@app.post("/transfer")
def transfer(from_account_id: int = Body(...), to_account_id: int = Body(...), amount: float = Body(...)): 
    
    from_account = None
    to_account = None
    
    for account in accounts: 
        if account["id"] == from_account_id: 
            from_account = account
        
        if account["id"] == to_account_id: 
            to_account = account
    
    if from_account is None: 
        return {"error": "Destination account not found"}
    
    if amount > from_account["balance"]: 
        return {"error": "Insufficient funds"}
    
    from_account["balance"] -= amount
    to_account["balance"] += amount
    
    return {"message": "Transfer succesful", "from account": from_account, "to account": to_account}