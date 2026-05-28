# insert(0, "GE100-FAST") chèn đơn hàng vào đầu danh sách nên các phần tử cũ bị dời sang phải.
# Sau khi chèn, "GE102-WRONG" chuyển sang index 2, nên sửa ở index 1 đã làm sai "GE101".
# pop(3) xóa phần tử theo vị trí nên không phù hợp để xóa theo tên đơn hàng; cần dùng remove("GE103-CANCEL").
# pop() không truyền index sẽ lấy phần tử cuối danh sách, nên chương trình lấy "GE104" thay vì đơn đầu tiên.
# Muốn lấy đơn hàng đầu tiên để giao cần dùng: current_order = express_orders.pop(0).

express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)