list_soccer = [
    {"id" : "CT007" , 
     "name_soccer" : "Nguyen Quang Hai" ,
     "sotranthidau" : 10 ,
     "goals" : 5,
     "duongKienTao" : 4 
     },
     {"id" : "CT008" , 
     "name_soccer" : "Nguyen Quang Son" ,
     "sotranthidau" : 0 ,
     "goals" : 0,
     "duongKienTao" : 0
     },
     {"id" : "CT009" , 
     "name_soccer" : "Nguyen Quang Thang" ,
     "sotranthidau" : 13 ,
     "goals" : 6,
     "duongKienTao" : 7
     },

]
def show_soccer(soccer_list) :
    if (len(soccer_list)) == 0 :
        print("danh sách chưa có cầu thủ nào !")
        return
    
    print("=== Hiển Thị Danh sách Cầu thủ ===")
    print(f" {'Mã CT':<10} | {'Họ Tên':<20} | {'Số Trận':<10} | {'bàn thắng':<10} | {'Kiến tạo':<10} | {'Hiệu suất':<10} | {'Xếp loại phong độ ':<30} | ")
    for i in soccer_list :
        DiemHieuSuat = i["sotranthidau"] + (i["goals"] * 3 ) + (i["duongKienTao"] * 2)

        if DiemHieuSuat < 15 : 
            phongDo = "Cần thanh lý / Cho mượn"
        elif DiemHieuSuat < 30 :
            phongDo = "Dự bị chiến lược" 
        elif DiemHieuSuat < 50 :
            phongDo = "Trụ cột đội bóng"
        else :
            phongDo = "Ngôi sao đẳng cấp"

        print(f" {i['id']:<10} | {i['name_soccer']:<20} | {i['sotranthidau']:<10} | {i['goals']:<10} | {i['duongKienTao']:<10} | {DiemHieuSuat:<10} | {phongDo:<30} | ")

def input_soccer(soccer_list) :
    new_soocer_input = {}
    
    while True :

        input_id = input("mời bạn nhập Id cầu thủ :")
        flag = 0 
    
        for i in soccer_list :
            if input_id == i["id"] or input_id == "" :
                print("mã cầu thủ không Hợp lệ !")
                flag = 1
            continue
        if flag == 0 :
            break

    while True :

        input_name = input("Mời bạn nhập vào tên cầu thủ !")

        if input_name == "" :
            print("Tên cầu thủ không được để trống !")
            continue 
        break

    while True :
        input_sotranthidau = int(input("Mời bạn nhập số trận thi đấu"))
        if input_sotranthidau < 0 or input_sotranthidau > 50 :
            print("giới hạn số trận tối đa một mùa")
            continue
        break

    while True :
        input_goals = int(input("Mời bạn nhập số bàn thắng"))
        if input_goals < 0  :
            print("   Số bàn thắng  phải lớn hơn hoặc bằng 0.")
            continue
        break
    while True :
        input_duongKienTao = int(input("Mời bạn nhập đường kiến tạo"))
        if input_duongKienTao < 0  :
            print("   Số đường kiến tạo phải lớn hơn hoặc bằng 0.")
            continue
        break

    new_soocer_input = {
        "id" : input_id , 
     "name_soccer" : input_name ,
     "sotranthidau" : input_sotranthidau ,
     "goals" : input_goals,
     "duongKienTao" : input_duongKienTao  
    }
    soccer_list.append(new_soocer_input)
    print(f"đã thêm thành công cầu thủ {input_name} ")



def update_soccer(soccer_list) :
        while True :
            input_id = input("nhập id cần sửa đổi : ")
            flag = 0 

            for i in soccer_list :
                if input_id == i["id"] :
                    flag = 1
                    while True :
                        i["sotranthidau"] = int(input("Mời bạn nhập số trận thi đấu"))
                        if i["sotranthidau"] < 0 or i["sotranthidau"] > 50 :
                            print("giới hạn số trận tối đa một mùa")
                            continue
                        else :
                            break
                    while True :
                        i["goals"] = int(input("Mời bạn nhập số bàn thắng"))
                        if i["goals"] < 0  :
                            print("   Số bàn thắng  phải lớn hơn hoặc bằng 0.")
                            continue
                        break
                    while True :
                        i["duongKienTao"] = int(input("Mời bạn nhập đường kiến tạo"))
                        if i["duongKienTao"] < 0  :
                            print("   Số đường kiến tạo phải lớn hơn hoặc bằng 0.")
                            continue
                        break
                if flag == 0 :
                    print("mã cầu thủ không tồn lại ")
                    break

            if flag == 1  :
                print(f"Đã Cập nhật thành công cầu thủ {input_id}")
                break
        
def delete_soccer(soccer_list) :
    while True :
        input_id = input("mời bạn nhập mã cầu thủ cần xóa !") 
        flag = 0 

        for i in soccer_list : 
            if input_id == i["id"] :
                while True :
                    print("Bạn có chắc chắn muốn xóa không ? (Y/N) :")
                    confirm = input().upper().strip()
                    if confirm == "Y" :
                        flag = 1 
                        soccer_list.remove(i)
                        print(f"xóa thành công {i}")
                    else :
                        print("bạn đã hủy xóa ")
                        break
            if flag == 0 :
                print("không tìm thấy Id ")
        print("bạn đã xóa thành công")
        break


        
        
def search_soccer(soccer_list) :
    while True :
        print("""
=== TÌM KIẾM CẦU THỦ ===
    1. TÌm theo mã CT
    2.Tìm theo họ tên CT
""")
        choice = int(input("chọn 1 hoặc 2 :"))

        if choice == 1 :
            result = []
            id_search  = input("nhập mã CT cần tìm : ").strip().upper()
        for s in soccer_list :
            if id_search == s["id"] :
                result.append(s)

            if len(result) > 0 :
                print("=== Kết quả tìm kiếm ===")
                show_soccer(result)
                break
            else :
                print("không tìm thấy cầu thủ")
        if choice == 2 :
            name_search = input("nhập name CT cần tìm : ").strip().upper()
            result = []
            for s in soccer_list :
                if name_search in s["name"].lower():
                    result.append(s)
                if len(result) > 0 :
                    print("=== Kết quả tìm kiếm ===")
                show_soccer(result)
                break
            else :
                print("không tìm thấy cầu thủ")
        else :
            print("lựa chọn không hợp lệ ")


                

def stratistical_score(soccer_list) :
    count = 0 

    for i in soccer_list: 
        if "Ngôi sao đẳng cấp" in i["phongDo"] :
            count += 1
            star = count
        elif "Trụ cột đội bóng" in i["phongDo"] :
            count += 1
            star = count
        elif "Ngôi sao đẳng cấp" in i["phongDo"] :
            count += 1
            star = count
        else :
            print
    
        
        
        
        
        

            


while True :
    choice = int(input("""
=== Mời bạn lựa chọn =====
1	Hiển thị danh sách cầu thủ
2	Tiếp nhận cầu thủ mới
3	Cập nhật thông tin và chỉ số
4	Xóa cầu thủ (Thanh lý hợp đồng)
5	Tìm kiếm cầu thủ
6	Thống kê phân loại phong độ
7	Thoát chương trình

Chọn từ (1-5) .... 
"""))
    match choice :
        case 1:
            show_soccer(list_soccer)
        case 2:
            input_soccer(list_soccer)
        case 3 :
            update_soccer(list_soccer)
        case 4 :
            delete_soccer(list_soccer)
        case 5 :
            search_soccer(list_soccer)
        case 6 :
            print

        case 7:
            print("bạn đã thoát chương trình !.")
            break
        case _:
            print("lựa chọn không hợp lệ !")
    