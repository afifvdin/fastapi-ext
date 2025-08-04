from pydantic import BaseModel, Field, field_validator


class User(BaseModel):
    name: str = Field(..., description="The name of the user")
    age: int = Field(..., description="The age of the user")

    @field_validator("age")
    def validate_age(cls, value: int) -> int:
        if value < 0:
            raise ValueError("Age must be a non-negative integer")
        return value


user = User(name="Alice", age=-1)

print(user.model_dump())
print(user.model_dump_json())
