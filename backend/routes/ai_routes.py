from fastapi import APIRouter
from schema.ai_schema import RagAnsSchema
from controllers.ai_controller import RagAnsController


router=APIRouter()




@router.post("/Ragans")
def GetRagAns(user:RagAnsSchema):
    return RagAnsController(user.query)

