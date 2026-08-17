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


class BlogsPage(BaseModel):
    blogs: list[BlogResponse]
    total_count: int
    page: int
    limit: int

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
