import datetime as dt

from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StockMovement(Base):
    __tablename__ = "stock_movements"
    __table_args__ = (
        CheckConstraint("reason IN ('purchase', 'sale', 'return')", name="ck_stock_movements_reason"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), index=True)
    purchase_item_id: Mapped[int] = mapped_column(ForeignKey("purchase_items.id"), index=True)
    change: Mapped[int]
    reason: Mapped[str] = mapped_column(String(20))
    date: Mapped[dt.date] = mapped_column(default=dt.date.today)
