from fastapi import APIRouter, Depends, HTTPException, status
from server.models import User, ProgramDocument
from server.dependencies.auth_dependency import get_current_user
from server.services.program_service import ProgramService
from beanie import PydanticObjectId

router = APIRouter(prefix="/program", tags=["Program"])

#response_model=Program

@router.get("/me", status_code=status.HTTP_200_OK)
async def get_user_program(user: User = Depends(get_current_user)):

    program = await ProgramService.get_active_program(user)

    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    return program

@router.post("/generate", status_code=status.HTTP_201_CREATED)
async def generate_program(user: User = Depends(get_current_user)):
    if not user.settings:
        raise HTTPException(status_code=400, detail="User workout settings not found")
    
    new_program = await ProgramService.generate_program(user, user.settings)
    return new_program

# @router.post("/program/{program_id}/complete_day")
# async def complete_day(program_id: str, day_name: str, user: User = Depends(get_current_user)):
#     program = await Program.get(PydanticObjectId(program_id))
#     if not program:
#         raise HTTPException(status_code=404, detail="Program not found")
    
#     if not hasattr(program, "completed_days") or program.completed_days is None:
#         program.completed_days = []
    
#     if day_name not in program.completed_days:
#         program.completed_days.append(day_name)
#         await program.save()
    
#     return {"status": "ok", "completed_days": program.completed_days}