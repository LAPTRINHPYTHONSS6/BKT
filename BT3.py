ton_kho = 100

while True:
	export = int(input("Nhập vào số lượng muốn xuất: "))
	if export < 0:
		print("Không được nhập số âm, vui lòng nhập lại!")
	elif export > ton_kho:
		print("Kho không đủ hàng, vui lòng nhập lại!")
	else:
		ton_kho -= export
		print("Xuất kho thành công!")
		print(f"Tồn kho còn lại là:[{ton_kho}]")
		break



