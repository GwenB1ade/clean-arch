from fastapi import APIRouter


router = APIRouter(prefix="/users")


@router.get("/")
async def me():
    return {"username": "Test1", "email": "example@exe.com"}
