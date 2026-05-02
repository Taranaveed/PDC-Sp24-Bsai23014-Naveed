from fastapi import FastAPI, HTTPException, Request # type: ignore
from pydantic import BaseModel # type: ignore

app = FastAPI()

# MIDDLEWARE  
@app.middleware("http")
async def add_student_id_header(request: Request, call_next):
    response = await call_next(request)
    # Your specific Roll Number
    response.headers["X-Student-ID"] = "Bsai23014" 
    return response

#  MOCK DATABASE  
# We store the document content and its version number here.
db = {
    101: {"content": "Initial StudySync Document", "version": 1}
}

class DocumentUpdate(BaseModel):
    content: str
    version: int
@app.get("/document/{doc_id}")
async def get_document(doc_id: int):
    if doc_id not in db:
        raise HTTPException(status_code=404, detail="Document not found")
    return db[doc_id]
@app.put("/document/{doc_id}")
async def update_document(doc_id: int, update: DocumentUpdate):
    if doc_id not in db:
        raise HTTPException(status_code=404, detail="Document not found")
    
    current_doc = db[doc_id]

    # THE FIX: Compare version numbers
    if update.version != current_doc["version"]:
        raise HTTPException(
            status_code=409, 
            detail=f"Conflict: Version mismatch. DB is at {current_doc['version']}, you sent {update.version}"
        )

    # Success path: Update content and increment version
    current_doc["content"] = update.content
    current_doc["version"] += 1
    
    return {"message": "Update successful", "new_version": current_doc["version"]}