from pydantic import BaseModel , Field ,ValidationError
class Customer(BaseModel):
    name:str
    age:int= Field(ge=0 , le = 120)
    email:str
    tags: list[str] = [] 
c= Customer(name="cherry",age=22,email="cxp@gmail.com")
print(c.age+1)
print(c.model_dump())
print(c.model_dump_json())

try:
    Customer(name="guru",age=-31,email="c@gmail.com")
except ValidationError as e:
    print(e)