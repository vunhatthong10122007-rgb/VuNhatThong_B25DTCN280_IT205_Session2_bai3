#  đầu vào có tên kiểu chuỗi và tuổi kiểu số nguyên 
#  đầu ra nếu thỏa mãn theo yêu cầu thì hiện giấy chuyển khám còn ko sẽ trả về lỗi 
# luồng - nhập tên tuổi - kiểm tra xem có trong độ tuổi nào nếu có thì in ra màn hình chuyên khám còn ko thì sẽ in ra lỗi 

name = input("Ho va ten benh nhan: ").strip()
age = int(input("Tuoi benh nhan: "))

if age < 0 or age > 150 or name == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif age<6:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif age < 80 :
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
elif age >= 80 :
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")

