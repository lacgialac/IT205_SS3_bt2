print("he thong gui mail thuong tet")

for employee in range(1, 4):
    print(f"dang xu ly Nhan vien {employee} ")
    woking_day= int(input("Nhap so ngay lam viec: "))

    if woking_day == 0 :
        print("Nhan vien khong lam viec, khong gui mail")
        continue

    bonus = woking_day * 200000
    print(f"Nhan vien {employee} co thuong tet: {bonus}")
