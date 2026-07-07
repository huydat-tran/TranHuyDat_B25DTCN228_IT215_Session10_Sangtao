from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import datetime
from starlette.exceptions import HTTPException as StarletteHTTPException

from database import engine, Base, get_db
from schemas import MembershipCreate, StandardResponse
import services

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.exception_handler(StarletteHTTPException)
async def global_http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "message": exc.detail,
            "data": None,
            "error_details": "Vi phạm dữ liệu",
            "timestamp": datetime.utcnow().isoformat(),
        },
    )


@app.post(
    "/memberships", response_model=StandardResponse, status_code=status.HTTP_201_CREATED
)
def create_membership(payload: MembershipCreate, db: Session = Depends(get_db)):
    is_success, status_code, message, data = services.process_create_membership(
        db, payload
    )

    if not is_success:
        raise HTTPException(status_code=status_code, detail=message)

    return StandardResponse(
        success=True,
        status_code=status_code,
        message=message,
        data={
            "id": data.id,
            "card_number": data.card_number,
            "customer_id": data.customer_id,
        },
        error_details=None,
        timestamp=datetime.utcnow(),
    )
