from fastapi import APIRouter

router = APIRouter()

@router.get("/users/{user_id}")
async def get_user_data(user_id: int):
    if user_id >= 10:
        # Logic to fetch user data starting with ID number 10
        return {"message": f'Fetching user data for ID {user_id}'}
    else:
        return {"error": "User ID must be greater than or equal to 10"}
