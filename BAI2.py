"""
    insert(0, "GE100-FAST") thêm đơn hàng vào đầu danh sách nên các index phía sau tăng thêm 1.
    express_orders[1] = "GE102-UPDATED" sửa nhầm vì sau khi insert, index 1 là "GE101".
    "GE102-WRONG" nằm ở index 2.
    pop(3) xóa theo index nên dễ xóa nhầm khi vị trí thay đổi.
    Muốn xóa đúng "GE103-CANCEL" nên dùng:
    remove("GE103-CANCEL")
    pop() không có index sẽ lấy phần tử cuối danh sách.
    current_order = express_orders.pop() lấy sai vì nó lấy "GE104" thay vì đơn đầu tiên.
    Muốn lấy đơn đầu tiên để giao:
    pop(0)
    Cần sửa:
        express_orders[1] → express_orders[2]
        pop(3) → remove("GE103-CANCEL")
        pop() → pop(0)
"""
# Danh sach đơn hang ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Them đơn hang moi vao cuoi danh sach
express_orders.append("GE104")

# Chèn đơn hang hoa toc vao đau danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders [2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng con lại:", express_orders)
print("Đơn hàng đang giao:", current_order)