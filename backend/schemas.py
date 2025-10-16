

from pydantic import BaseModel, Field

class User_Input_Model(BaseModel):
    token: str | None = Field( default='user123token', title="The token of user")
    question: str = Field(default='Hey! Maya', title='Question of User')

class Output_Model(BaseModel):
    question: str = Field(title='Question of User')
    answer: str = Field(title='Answer of User Question')
    timestamp: str = Field(title='Timestamp User Answer of Question')

    