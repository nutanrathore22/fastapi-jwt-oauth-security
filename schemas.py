from pydantic import BaseModel, EmailStr, Field

# =====================================================
# ====================== USERS =========================
# =====================================================

# Create User (Registration)
class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=4)

# Login User
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Response User (Password hide rahega)
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


# =====================================================
# ==================== PRODUCTS ========================
# =====================================================

# Create Product
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    price: int = Field(..., gt=0)

# Response Product
class ProductResponse(BaseModel):
    id: int
    name: str
    price: int

    class Config:
        from_attributes = True


# =====================================================
# ===================== ORDERS =========================
# =====================================================

# Create Order
class OrderCreate(BaseModel):
    user_id: int
    product_id: int

# Response Order
class OrderResponse(BaseModel):
    id: int
    user_id: int
    product_id: int

    class Config:
        from_attributes = True