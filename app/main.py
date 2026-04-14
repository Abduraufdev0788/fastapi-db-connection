from fastapi import FastAPI
from app.database.database import engine, Base
from app.routers import products, users

app = FastAPI()

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(products.router, prefix="/products", tags=["products"])

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Ishlayapti 🚀"}