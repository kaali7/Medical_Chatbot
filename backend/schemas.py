

from pydantic import BaseModel, Field
from typing import Optional, Annotated

class User_Input_Model(BaseModel):
    token: str | None = Field( default='user123token', title="The token of user")
    question: str = Field(default='Hey! Maya', title='Question of User')
    