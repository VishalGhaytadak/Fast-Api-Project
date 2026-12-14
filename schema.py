from pydantic import BaseModel,ConfigDict,Field

class PostBase(BaseModel):
    title:str=Field(min_length=1,max_length=50)
    author:str=Field(min_length=1,max_length=50)
    content:str=Field(min_length=1,max_length=150)


class CreatePost(PostBase):
    pass


class ResponsePost(PostBase):
    model_config=ConfigDict(from_attributes=True)
       
    id:int
    date_posted:str

