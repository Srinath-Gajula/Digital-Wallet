from fastapi import FastAPI, Depends
from app.routes import auth, fund, pay, stmt, product, buy, bal
from app.core.auth import get_current_user
from app.models.user import User
from app.core.db import engine, Base

# IMPORTANT: import all models so SQLAlchemy sees them
from app.models import user, product_model

app = FastAPI()

# THIS CREATES TABLES
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth.router)
app.include_router(fund.router)
app.include_router(pay.router)
app.include_router(bal.router)
app.include_router(stmt.router)
app.include_router(product.router)
app.include_router(buy.router)


@app.get("/")
def home():
    return {"message": "Wallet API is running 🚀"}


@app.get("/protected")
def protected_route(current_user: User = Depends(get_current_user)):
    return {"message": f"Hello, {current_user.username}! You're authenticated."}