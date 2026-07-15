from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import relations

Base = declarative_base()

package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id", Integer, ForeignKey("packages.id"), primary_key=True),
    Column("truck_id", Integer, ForeignKey("trucks.id"), primary_key=True)
)

class Warehouse(Base):
    """Thực thể 1: Nhà kho"""
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(String(150), nullable=False)
    location = Column(String(255), nullable=False)

    # Quan hệ 1 - N: Một nhà kho chứa nhiều kiện hàng
    # Tham chiếu đến thuộc tính 'warehouse' bên trong class Package
    packages = relationship("Package", back_populates="warehouse")


class Package(Base):
    """Thực thể 2: Kiện hàng"""
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    package_code = Column(String(50), unique=True, nullable=False) # Đảm bảo không trùng lặp
    weight = Column(Float, nullable=False)

    # Khóa ngoại 1-N: Phải đặt ở bảng phía "Nhiều" (Mỗi kiện hàng thuộc 1 nhà kho)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    warehouse = relationship("Warehouse", back_populates="packages")

    # Quan hệ 1 - 1 với Waybill
    # QUY TẮC CẤU HÌNH: Bắt buộc dùng uselist=False để trả về đối tượng đơn lẻ
    waybill = relationship("Waybill", back_populates="package", uselist=False)

    # Quan hệ N - N với Truck
    # Cấu hình secondary trỏ về bảng trung gian package_truck
    trucks = relationship("Truck", secondary=package_truck, back_populates="packages")


class Waybill(Base):
    """Thực thể 3: Vận đơn chi tiết"""
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(100), unique=True, nullable=False)
    shipping_status = Column(String(50))

    # Khóa ngoại 1-1: Phải có ràng buộc unique=True ở bảng phụ
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True)
    package = relationship("Package", back_populates="waybill")


class Truck(Base):
    """Thực thể 4: Xe tải vận chuyển"""
    __tablename__ = "trucks"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String(20), unique=True, nullable=False)

    # Quan hệ N - N với Package
    # Cấu hình secondary trỏ về bảng trung gian package_truck
    packages = relationship("Package", secondary=package_truck, back_populates="trucks")