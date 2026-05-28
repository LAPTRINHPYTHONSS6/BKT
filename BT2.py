num_error = 0
count = 1
while True:
	user_input = int(input(f"Nhập vào số lượng hàng lỗi của quầy {count}: "))
	if user_input != -1:
		num_error += user_input
		count += 1
	else:
		print("Đã thống kê xong!")
		break
print("Tổng số hàng lỗi thu hồi trong ngày là:",num_error)

