from sqlalchemy.orm import Session
from models import CustomerModel, MembershipModel
from schemas import MembershipCreate


def process_create_membership(db: Session, payload: MembershipCreate):
    customer = (
        db.query(CustomerModel).filter(CustomerModel.id == payload.customer_id).first()
    )

    if not customer:
        return False, 404, "Khách hàng không tồn tại trên hệ thống", None

    existing_card = (
        db.query(MembershipModel)
        .filter(MembershipModel.card_number == payload.card_number)
        .first()
    )

    if existing_card:
        return False, 400, "Mã số thẻ thành viên này đã được sử dụng", None

    new_membership = MembershipModel(
        card_number=payload.card_number, customer_id=payload.customer_id
    )
    db.add(new_membership)

    try:
        db.commit()
        db.refresh(new_membership)
        return True, 201, "Tạo thẻ thành viên VIP thành công", new_membership
    except Exception:
        db.rollback()
        return False, 500, "Lỗi hệ thống khi lưu dữ liệu", None
