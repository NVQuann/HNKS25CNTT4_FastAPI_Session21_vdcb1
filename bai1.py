import bcrypt

def hash_password(password: str):
    return bcrypt.hashpw(password=password.encode("utf-8"), salt=bcrypt.gensalt(rounds=12)).decode("utf-8")

def verify_password(password:str, hash_password: str):
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password=hash_password.encode("utf-8"))


if __name__ == "__main__":
    password = "Rikkei@123"
    hashed_password = hash_password(password)
    print(hashed_password)
    print(verify_password("Rikkei@123", hashed_password))
    print(verify_password("Rikkei@456", hashed_password))
    
# Vì sao không nên lưu mật khẩu trực tiếp vào database?
# Nếu như hacker xâm nhập thì có thể lấy được toàn bộ mậu khẩu của người dùng ngay lập tức
# Người dùng thường dùng một mật khẩu cho nhiều tài khoản. Lộ mật khẩu ở hệ thống này sẽ làm mất an toàn ở hệ thống khác.

#  Vì sao cùng một mật khẩu nhưng hai lần băm tạo ra hai chuỗi hash khác nhau?
# Vì bcrypt có hàm salt tạo ra chuỗi muối khác nhau với 12 ký tự chuỗi khiến cho
# tạo ra muối ngẫu nhiên cho mỗi lần băm

# Salt có tác dụng gì trong việc chống Rainbow Table?
# Rainbow Table là một bảng dữ liệu khổng lồ do hacker tạo sẵn, chứa hàng triệu mật khẩu phổ biến kèm theo
# chuỗi hash tương ứng của chúng để tra cứu ngược (giải mã) cực nhanh.

# Salt vô hiệu hóa Rainbow Table bằng cách:
# Thay đổi chuỗi đầu vào: Salt thêm một đoạn ký tự ngẫu nhiên vào 
# trước hoặc sau mật khẩu của bạn.

# Làm giảm tác dụng của bảng tra cứu: Mật khẩu "123456" khi thêm muối x9F2 sẽ thành "123456x9F2". 
# Chuỗi hash tạo ra sẽ hoàn toàn xa lạ và không nằm trong Rainbow Table có sẵn.