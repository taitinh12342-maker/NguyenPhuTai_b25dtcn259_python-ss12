 saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
        print("1. Xem danh sách sổ tiết kiệm")
        print("2. Mở sổ tiết kiệm mới")
        print("3. Cập nhật thông tin sổ tiết kiệm")
        print("4. Tất toán hoặc xóa sổ tiết kiệm")
        print("5. Tính lãi dự kiến khi đến hạn")
        print("6. Kiểm tra điều kiện rút trước hạn")
        print("7. Thoát chương trình")
        
        choice = input("Nhập lựa chọn của bạn (1-7): ").strip()
        if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")
            continue
            
        if choice == "1":
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("\nDanh sách sổ tiết kiệm:")
                for index, acc in enumerate(saving_accounts, start=1):
                    print(f"{index}. Mã sổ: {acc['account_id']} | "
                          f"Khách hàng: {acc['customer_name']} | "
                          f"Số tiền gửi: {acc['balance']} | "
                          f"Kỳ hạn: {acc['term_months']} tháng | "
                          f"Lãi suất: {acc['interest_rate']}%/năm | "
                          f"Trạng thái: {acc['status']}")
                          
        elif choice == "2":
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            
            is_duplicate = False
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
    
            customer_name = input("Nhập tên khách hàng: ").strip()
            if not customer_name:
                print("Tên khách hàng không được để trống")
                continue
            try:
                balance = int(input("Nhập số tiền gửi: "))
                term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
                if balance <= 0 or term_months <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    continue
            except ValueError:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            try:
                interest_rate = float(input("Nhập lãi suất năm: "))
                if interest_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    continue
            except ValueError:
                # Bẫy số 4: Lãi suất năm là chữ
                print("Lãi suất không hợp lệ!")
                continue
                
            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": interest_rate,
                "status": "active"
            }
            saving_accounts.append(new_account)
            print(f"Mở sổ tiết kiệm {account_id} thành công!")

        elif choice == "3":
            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if found_account["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
                
            customer_name = input("Nhập tên khách hàng mới: ").strip()
            if not customer_name:
                print("Tên khách hàng không được để trống")
                continue
                
            try:
                balance = int(input("Nhập số tiền gửi mới: "))
                term_months = int(input("Nhập kỳ hạn mới theo tháng: "))
                if balance <= 0 or term_months <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    continue
            except ValueError:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
                
            try:
                interest_rate = float(input("Nhập lãi suất năm mới: "))
                if interest_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    continue
            except ValueError:
                print("Lãi suất không hợp lệ!")
                continue
                
            found_account["customer_name"] = customer_name
            found_account["balance"] = balance
            found_account["term_months"] = term_months
            found_account["interest_rate"] = interest_rate
            print(f"Cập nhật sổ tiết kiệm {account_id} thành công!")

        elif choice == "4":
            account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            found_account["status"] = "closed"
            print(f"Tất toán sổ tiết kiệm {account_id} thành công! (Trạng thái: closed)")

        elif choice == "5":
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
                
            balance = found_account["balance"]
            interest_rate = found_account["interest_rate"]
            term_months = found_account["term_months"]
            
            interest = balance * interest_rate / 100 * term_months / 12
            total_receive = balance + interest
            
            print(f"\n--- Kết quả tính lãi dự kiến ({account_id}) ---")
            print(f"Tiền gốc gửi: {balance} VND")
            print(f"Tiền lãi dự kiến: {interest:.2f} VND")
            print(f"Tổng tiền nhận khi đến hạn: {total_receive:.2f} VND")

        elif choice == "6":
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
                
            try:
                actual_months = int(input("Nhập số tháng thực gửi: "))
                if actual_months <= 0:
                    print("Số tháng thực gửi không hợp lệ!")
                    continue
            except ValueError:
                print("Số tháng thực gửi không hợp lệ!")
                continue
                
            balance = found_account["balance"]
            original_term = found_account["term_months"]
            if actual_months < original_term:
                applied_rate = 0.5
                print("-> Khách hàng rút TRƯỚC HẠN. Áp dụng lãi suất không kỳ hạn: 0.5%/năm.")
            else:
                applied_rate = found_account["interest_rate"]
                print(f"-> Khách hàng rút ĐÚNG/QUÁ HẠN. Áp dụng lãi suất ban đầu: {applied_rate}%/năm.")
                
            # Tính toán thực nhận dựa trên số tháng thực gửi
            actual_interest = balance * applied_rate / 100 * actual_months / 12
            actual_total = balance + actual_interest
            
            print(f"Tiền lãi thực nhận: {actual_interest:.2f} VND")
            print(f"Tổng tiền thực nhận: {actual_total:.2f} VND")

        elif choice == "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý tài khoản tiết kiệm TechBank. Tạm biệt!")
            break

if __name__ == "__main__":
    main()