while True:    
    print("HỆ THÔNG QUẢN LÝ NỘI DUNG TIKTOK")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiểm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")

    choise=input("Mời bạn chọn chức năng (1-5):").strip()
    if not choise<1 or choise>5:
        print("lựa chọn không hợp lệ")
        continue
    if not choise.isdigit():
        print("lựa chọn không hợp lệ")
        continue

    choise=int(choise)
    if choise==1:
        name=input("mời bạn nhập tên tài khoản: ").strip()
        if name =="":
            print("Tên tài khoản không được rỗng")
            continue
        spent=input("mời bạn nhập tên đề video: ").strip().title()
        describe=input("mời bạn nhập mô tả video: ").strip()
        if describe == "":
            print("Mô tả video không được rỗng")
            continue
        hashtag=input("mời nhập danh sách hashtag( cách nhau bởi dấu phẩy): ").strip()

        describe_leng=len(describe)
        describe_count=len(describe.split())

        hashtag_list=[h.strip() for h in hashtag.split(",") if h.strip() != ""]
        hashtag_count = len(hashtag_list)

        print(f"Tên tài khoản : {name}")
        print(f"Tiêu đề video : {spent}")
        print(f"Mô tả video : {describe}")
        print(f"độ dài mô tả video : {describe_leng}")
        print(f"số lượng từ trong mô tả video : {describe_count}")
        print(f"danh sách hashtag chữ hoa : {hashtag.upper()}")
        print(f"danh sách hashtag chữ thường : {hashtag.lower()}")
        print(f"số lượng hashtag :{hashtag_count}")

    elif choise==2:
        if name == "":
            print("Vui lòng thực hiện Chức năng 1 để nhập tên tài khoản trước!")
            continue
        fullname=name.strip().lower()
        if fullname.startswith("@"):
            list_name=fullname
        else:
            list_name="@" + fullname

        print(f"tên tài khoản sau khi chuẩn hoá là {list_name}") 

    elif choise==3:
        new_hashtag=input("Mời nhập một hashtag để kiểm tra").strip()
        error_hashtag=""
        if len(new_hashtag)==0:
            error_hashtag="không được để rỗng"
        elif not new_hashtag.startswith("#"):
            error_hashtag=" phải bắt đầu bằng ký tự #"
        elif " " in new_hashtag:
            error_hashtag="không được chứa khoảng trắng"
        elif len(new_hashtag)<2:
            error_hashtag="phải có ít nhất 2 ký tự, bao gồm cả ký tự #"
        else:
            content_hashtag=new_hashtag[1:]
            content_check=content_hashtag.replace("-","")
            if not content_check.isalnum() and len(content_hashtag) > 0:
                error_message = "Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #."
        if error_hashtag=="":
            print("Hashtag hợp lệ")
            if hashtag=="":
                hashtag=new_hashtag
            else:
                    hashtag += "," + new_hashtag
            print(f"Đã thêm thành công! Danh sách hashtag hiện tại: {hashtag}")
        else:
            print(f"=> Hashtag KHÔNG hợp lệ! Lý do: {error_hashtag}")
    elif choise==4:
        if describe == "":
            print("Vui lòng thực hiện Chức năng 1 để nhập tên tài khoản trước!")
            continue
        search_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ khóa thay thế: ")
        if search_word in describe:
            app_word = describe.count(search_word)
            new_describe=describe.replace(search_word, replace_word)
            print(f"- Mô tả sau khi thay thế: {new_describe}")
            print(f"- Số lần từ khóa '{search_word}' xuất hiện trong mô tả: {app_word}")
            describe = new_describe
        else:
            print(f"\n[Thông báo]: Không tìm thấy từ khóa '{search_word}' trong mô tả video.")
    elif choise==5:
        print("thoát chương trình")
        break
'''
1. Phân tích Input / Output: choise: Lựa chọn chức năng từ Menu (Kiểu dữ liệu: Chuỗi ký tự String, sau đó ép kiểu sang Số nguyên Integer).
name (Tên tài khoản), spent (Tiêu đề), describe (Mô tả): Chuỗi ký tự (String).
hashtag / new_hashtag: Danh sách hashtag nhập vào, phân tách bằng dấu phẩy (String).
search_word, replace_word: Từ khóa cần tìm và từ khóa thay thế (String).
2. Đề xuất giải pháp:.strip(): Loại bỏ toàn bộ khoảng trắng thừa ở hai đầu chuỗi (Dùng để bắt bẫy dữ liệu rỗng và chuẩn hóa).
.isdigit(): Kiểm tra một chuỗi có cấu thành hoàn toàn từ các chữ số hay không (Dùng để bẫy lỗi nhập menu).
.title(): Viết hoa chữ cái đầu tiên của từng từ trong chuỗi.
.lower() / .upper(): Chuyển đổi toàn bộ chuỗi thành dạng viết thường / viết hoa.
.split(): Chia nhỏ chuỗi thành một danh sách (List) dựa trên ký tự ngăn cách (Cắt từ bằng khoảng trắng, cắt hashtag bằng dấu phẩy ,).

'''