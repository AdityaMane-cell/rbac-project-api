from pydantic import BaseModel

# token acts as an digital credential that is used to verify identity without repeatedly sending password
class Token(BaseModel):
    access_token: str
    token_type: str="bearer"