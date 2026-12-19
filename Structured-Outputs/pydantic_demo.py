from pydantic import BaseModel, ValidationError

class Candidate(BaseModel):
    name: str
    email: str
    skills: list[str]
    experience: int


candidate_data = {
    "name": "Rahul sharma",
    "email": "rahul@gmail.com",
    "skills": ["java","python"],
    "experience": 3
    
}

try:
    candidate = Candidate.model_validate(candidate_data)
    print("VALID CANDIDATE:")
    print(candidate)
    print("NAME:", candidate.name)
    print("EMAIL:", candidate.email)
    print("EXPERIENCE:", candidate.experience)
except ValidationError as error:
    print("Validation failed")
    print(error)
