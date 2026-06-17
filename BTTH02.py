class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "basic"
        self.profiles = []
    
    @property
    def password(self):
        return "********"
    
    @password.setter
    def password(self, new_pass):
        if len(new_pass) < 6:
            raise ValueError("Mật khẩu phải có ít nhất 6 ký tự")
        
        self.__password = new_pass

    @property
    def plan(self):
        return self.__plan
    
    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        return False
    
    @classmethod
    def update_max_profiles(cls, new_limit): 
        if new_limit <= 0:
            print("giới hạn số lượng Profile không hợp lệ")
            return
        
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= 6:
            print("Đã đạt giới hạn số lượng Profile")
            return
        
        self.profiles.append(profile_name)
        print(f"Thêm thành công profiles: {profile_name}")

    def upgrade_plan(self, new_plan):
        if new_plan not in ["Basic", "Standard", "Premium"]:
            print("không hợp lệ")
            return
        
        self.__plan = new_plan

        print("Thành công nâng cấp")

    def display_info(self):
        print(f"email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(f"profiles: {self.profiles}")

def regis_account():
    print("--- Đăng ký ---")

    while True:
        email = input("Nhập email: ")

        if not NetflixAccount.validate_email(email):
            print("Email không đúng định dạng")
            continue
        break

    account = NetflixAccount(email)

    while True:
        password = input("Nhập mật khẩu: ")

        try:
            account.password = password

            break
        except ValueError as e:
            print(e)

    print("Đăng ký tài khoản thành công")

    return account

def view_account(account):
    if account is None:
        print("Chưa có tài khoản tồn tại")
        return
    
    account.display_info() 

def add_viewer(account):
    if account is None:
        print("Chưa có tài khoản tồn tại")
        return
    
    name = input("nhập tên Profile mới: ")

    account.add_profile(name)

def update_Plan(account):
    if account is None:
        print("Chưa có tài khoản tồn tại")
        return
    
    print("các gói cước: Basic, Standard, Premium")

    new_plan = input("Chọn gói cước: ")

    account.upgrade_plan(new_plan)

def update_Netflix():
    while True:
        try:
            limit = int(input("Giới hạn mới: "))
            break
        except:
            print("Dữ liệu không hợp lệ")
            continue
    
    NetflixAccount.update_max_profiles(limit)

    print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {limit}")

def main(): 
    current_account = None

    while True:
        print("""
        ===== NETFLIX ACCOUNT MANAGER =====
        1. Đăng ký tài khoản mới
        2. Xem thông tin tài khoản
        3. Thêm người xem
        4. Nâng cấp gói cước
        5. Cập nhật chính sách Netflix
        6. Thoát chương trình
        ===================================
        """)

        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                current_account = regis_account()
            case "2":
                view_account(current_account)
            case "3":
                add_viewer(current_account)
            case "4":
                update_Plan(current_account)
            case "5":
                update_Netflix()
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ !!!")
main()