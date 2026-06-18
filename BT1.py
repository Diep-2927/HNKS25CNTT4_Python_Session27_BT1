from abc import ABC, abstractmethod

class BaseAccount(ABC):
    bank_name = "Vietcombank"
    def __init__(self, account_name, account_number, balance=0.0):
        self.__balance = float(balance)
        self.account_name = account_name.strip().upper()
        self.account_number = account_number

    @property
    def balance(self):
        return self.__balance
    
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name

    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            raise TypeError("Lỗi: Chỉ có thể cộng gộp với một tài khoản ngân hàng hợp lệ!")
        return self.balance + other.balance
    
    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            raise TypeError("Lỗi: Chỉ có thể so sánh với một tài khoản ngân hàng hợp lệ!")
        return self.balance < other.balance
    
    def _increase_amount(self, amount):
        self.__balance += float(amount)
    
    def _decrease_amount(self, amount):
        self.__balance -= float(amount)
    
class SavingsAccount(BaseAccount):
    def __init__(self, interest_rate, account_name, account_number, balance=0.0):
        super().__init__(account_name, account_number, balance)
        self.interest_rate = float(interest_rate)

    def deposit(self, amount):
        if amount > 0:
            self._increase_amount(amount)
            print(f"Đã nạp {amount:,.0f} VND. Số dư mới: {self.balance:,.0f} VND")

    def withdraw(self, amount):
        penalty = amount * 0.02
        total_amount = amount + penalty
        if self.balance >= total_amount:
            self._decrease_amount(total_amount)
            print(f"Rút tiền thành công!")
            print(f"Số tiền rút: {amount:,.0f} VND")
            print(f"Phí phạt rút trước hạn (2%): {penalty:,.0f} VND")
            print(f"Số dư còn lại: {self.balance:,.0f} VND")
        else:
            print("Lỗi: Số dư không đủ để rút (bao gồm cả phí phạt)!")

    def apply_interest(self):
        print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
        print(f"Số dư trước tính lãi: {self.balance:,.0f} VND")
        print(f"Lãi suất năm: {self.interest_rate * 100}%")
        interest = self.balance * self.interest_rate
        self._increase_amount(interest)
        print(f"Tiền lãi nhận được: +{interest:,.0f} VND")
        print(f"Số dư mới sau khi cộng lãi: {self.balance:,.0f} VND")


class CreditAccount(BaseAccount):
    def __init__(self, credit_limit, account_name, account_number, balance=0.0):
        super().__init__(account_name, account_number, balance)
        self.credit_limit = float(credit_limit)

    def deposit(self, amount):
        if amount > 0:
            self._increase_amount(amount)
            print(f"Đã thanh toán dư nợ {amount:,.0f} VND. Số dư hiện tại: {self.balance:,.0f} VND")

    def withdraw(self, amount):
        if (self.balance - amount) >= -self.credit_limit:
            self._decrease_amount(amount)
            print("Rút tiền thành công! (Sử dụng hạn mức thấu chi)")
            print(f"Số tiền rút: {amount:,.0f} VND")
            print(f"Số dư hiện tại: {self.balance:,.0f} VND")
        else:
            print(f"Từ chối: Vượt quá hạn mức tín dụng ({self.credit_limit:,.0f} VND)!")

class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5000000:
            reward = amount * 0.01
            print(f"Chúc mừng! Bạn được hoàn lại {reward:,.0f} VND cho giao dịch này.")
            return reward
        return 0

class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def deposit(self, amount):
        super().deposit(amount)
        reward = self.cashback_reward(amount)
        if reward > 0:
            self._increase_amount(reward)
            print(f"Số dư mới: {self.balance:,.0f} VND") 

class VNPayGateway:
    """Cổng thanh toán VNPay"""
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        
        account._decrease_amount(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND.")

class ViettelMoneyGateway:
    """Cổng thanh toán Viettel Money"""
    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}...")
        account._decrease_amount(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND.")
        
def open_account(accounts):
    print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
    sub_choice = input(""" 1. Savings Account (Tài khoản Tiết kiệm)
2. Credit Account (Tài khoản Tín dụng)
3. Hybrid Account (Tài khoản Đa năng)
Chọn loại tài khoản (1-3): """)
    
    if sub_choice not in ["1", "2", "3"]:
        print("Lựa chọn không hợp lệ!")
        return None
    
    account_number = input("Nhập số tài khoản 10 chữ số: ")
    if not BaseAccount.validate_account_number(account_number):
        print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        return None
        
    account_name = input("Nhập tên chủ tài khoản: ")
    if not account_name:
        print("Vui lòng không để trống tên tài khoản")
        return
    new_account = None

    if sub_choice == "1":
        try:
            interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
        except ValueError:
            print("Vui lòng nhập lãi suất là số thực")
            return
        new_account = SavingsAccount(interest_rate, account_name, account_number)
    elif sub_choice == "2":
        try:
            credit_limit = float(input("Nhập hạn mức tín dụng: "))
        except ValueError:
            print("Vui lòng nhập hạn mức là số thực")
            return 
        new_account = CreditAccount(credit_limit, account_name, account_number)
    elif sub_choice == "3":
        try:
            interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
        except ValueError:
            print("Vui lòng nhập lãi suất là số thực")
            return
        new_account = HybridAccount(interest_rate, account_name, account_number)
        
    if new_account:
        accounts.append(new_account)
        print("Mở tài khoản thành công!")
        print(f"Chủ tài khoản: {new_account.account_name} | Số TK: {new_account.account_number}")
        return new_account
    
def display_account_info_and_mro(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    account_type = current_account.__class__.__name__
    print("--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
    print(f"Loại tài khoản: {account_type}")
    print(f"Ngân hàng: {current_account.bank_name}")
    print(f"Số tài khoản   : {current_account.account_number}")
    print(f"Chủ tài khoản  : {current_account.account_name}")
    print(f"Số dư: {current_account.balance:,.0f} VND")

    if account_type == "SavingsAccount" or account_type == "HybridAccount":
        print(f"Lãi suất: {current_account.interest_rate * 100}% / năm")
        
    elif account_type == "CreditAccount":
        print(f"Hạn mức tín dụng: {current_account.credit_limit:,.0f} VND")


def process_transaction(current_account):
    if not current_account:
        print("Lỗi: Chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    
    sub_choice = input("""--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
Chọn giao dịch (1-2):  """)
    if sub_choice not in ["1", "2"]:
        print("Lựa chọn không hợp lệ!")
        return
    try:
        raw_amount = input("Nhập số tiền giao dịch: ").replace(',', '')
        amount = float(raw_amount)
        
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0!")
            return
            
    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ (chỉ nhập số).")
        return
    
    if sub_choice == "1":
        current_account.deposit(amount)
    elif sub_choice == "2":
        current_account.withdraw(amount)


def process_interest(current_account):
    if not current_account:
        print("[!] Lỗi: Chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    
    account_type = current_account.__class__.__name__
    if account_type == "CreditAccount":
        print("Tính năng không hỗ trợ cho Tài khoản Tín dụng.")
        return
    current_account.apply_interest()
    
def process_overloading(current_account, accounts):
    if not current_account:
        print("Lỗi: Chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    
    other_accounts = [acc for acc in accounts if acc.account_number != current_account.account_number]
    if not other_accounts:
        print("Hệ thống hiện chưa có tài khoản nào khác để so sánh. Vui lòng tạo thêm tài khoản mới.")
        return
    
    print("--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
    print(f"Tài khoản hiện tại (A): {current_account.account_name} (Số dư: {current_account.balance:,.0f} VND)")

    target_number = input("Chọn tài khoản đối ứng (B) từ danh sách hệ thống: ")

    target_account = None
    for acc in other_accounts:
        if acc.account_number == target_number:
            target_account = acc
            break
            
    if not target_account:
        print("Không tìm thấy tài khoản đối ứng với số tài khoản vừa nhập!")
        return
    
    if current_account < target_account:
        compare_result = "NHỎ HƠN"
    elif target_account < current_account:
        compare_result = "LỚN HƠN"
    else:
        compare_result = "BẰNG"

    print(f"[Kết quả So sánh (__lt__)]: Số dư tài khoản A {compare_result} số dư tài khoản B.")

    total_balance = current_account + target_account
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total_balance:,.0f} VND.")
    
def process_payment(payment_gateway, account, amount):
    try:
        payment_gateway.execute_pay(account, amount)
    except AttributeError:
        print("Lỗi: Cổng thanh toán không hợp lệ hoặc chưa được tích hợp.")

def handle_bill_payment(current_account):
    if not current_account:
        print("Lỗi: Chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
    print("1. Thanh toán qua VNPay")
    print("2. Thanh toán qua Viettel Money")
    print("3. Thanh toán qua Cổng lỗi (Test bẫy dữ liệu)") 
    
    gw_choice = input("Chọn cổng thanh toán (1-3): ")

    if gw_choice not in ["1", "2", "3"]:
        print("Lựa chọn không hợp lệ!")
        return

    try:
        amount = float(input("Nhập số tiền hóa đơn: ").replace(',', ''))
        if amount <= 0:
            print("Số tiền phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Vui lòng nhập số hợp lệ.")
        return
    gateway = None
    if gw_choice == "1":
        gateway = VNPayGateway()
    elif gw_choice == "2":
        gateway = ViettelMoneyGateway()
    elif gw_choice == "3":
        gateway = "FakeGateway_Not_A_Class" 
    process_payment(gateway, current_account, amount)
    
def main():
    accounts = []
    current_account = None   
    while True:
        choice = input("""===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====
1. Mở tài khoản mới (Chọn loại tài khoản)
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)
4. Tích lũy / Áp dụng lãi suất định kỳ
5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)
6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)
7. Thoát chương trình
==============================================
Chọn chức năng (1-7):  """)
        if choice == "1":
            created_acc = open_account(accounts)
            if created_acc:
                current_account = created_acc
                
        elif choice == "2":
           display_account_info_and_mro(current_account)
        elif choice == "3":
            process_transaction(current_account)
        elif choice == "4":
            process_interest(current_account)
        elif choice == "5":
            process_overloading(current_account, accounts)
        elif choice == "6":
            handle_bill_payment(current_account)
        elif choice == "7":
            print("Cảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
            break
        else:
            print("Vui lòng nhập đúng số từ Menu!")

if __name__ == "__main__":
    main()