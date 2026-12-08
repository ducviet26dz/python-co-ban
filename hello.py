#quầy bán vé rạp chiếu phim mini
while True:
    k = int(input("nhập số khách hàng:"))
    if k >=1 and k <= 7:
        break
    else:
        print("nhập sai, nhập lại:")
def tinh_gia_ve(loai_ve):
    if loai_ve == "thường":
        return 50
    elif loai_ve == "vip":
        return 80
    elif loai_ve == "vippro":
        return 120
    else:
        return 0
def ban_ve(k, ds_ve):
    for i in range(k):
        while True:
            ve = input("loại vé khách đặt(thường / vip / vippro:")
            gia = tinh_gia_ve(ve)
            if gia > 0:
                ds_ve.append(gia)
                print("vé quý khách đã được đặt:")
                break
            else:
                print("vé không hợp lệ, vui lòng nhập lại:")
def thong_ke_rap(ds_ve):
    tong=0
    gia_ve_80= 0
    max_val = 0
    for j in ds_ve:
        tong +=j
        if j >= 80:
         gia_ve_80 += 1
        if j > max_val:
            max_val = j
    return tong, gia_ve_80, max_val
if __name__ == "__main__":
    ds_ve = []
    ban_ve(k, ds_ve)
    tong, gia_ve_80, max_val= thong_ke_rap(ds_ve)
    print(ds_ve)
    print(tong)
    print(gia_ve_80)
    print(max_val)