from fastapi import APIRouter,UploadFile,File
from services.ai_service import(upload_save)

router=APIRouter()



@router.post("/upload")


async def upload_file(file:UploadFile=File(...)):
    upload_save(file.file,file.filename)
    return{
        "filename":file.filename,
        "content_type":file.content_type
    }