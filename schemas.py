from pydantic import BaseModel


# input Schema

class BlogCreate(BaseModel):
    title: str
    body: str
    user_id: int
    

# output Schema
class BlogResponse(BaseModel):
    id: int
    title: str
    body: str
    user_id: int

    class Config:
        from_attributes = True

# output Schema
class BlogResponse(BaseModel):
    id: int
    title: str
    body: str
    user_id: int

    class Config:
        from_attributes = True
