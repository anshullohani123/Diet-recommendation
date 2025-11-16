from pydantic import BaseModel

class RecommendRequest(BaseModel):
    age: int
    weight :int 
    height : int 
    diet_preference: str
    health_goal: str
    activity_level:str


class RecommendResponse(BaseModel):
    name: str
    nutritional_density: float
    caloric_value: float