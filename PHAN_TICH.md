# phan tich bai boarding order

## 1. muc tieu

bai toan can tron hai danh sach khach dat ve qua app va mua ve tai quay

ca hai danh sach da duoc sap xep tang dan theo gio

can tao ra thu tu len xe chung theo gio tang dan

neu hai khach co cung gio thi uu tien khach dat qua app

khong duoc dung sort hoac sorted

khong duoc lam thay doi hai danh sach ban dau

## 2. du lieu dau vao

danh sach app

- 07:05 V512
- 07:20 V430
- 08:00 V601

danh sach counter

- 07:05 V108
- 07:40 V220
- 09:10 V305

ket qua can nhan duoc

- V512
- V108
- V430
- V220
- V601
- V305

so khach dat qua app la 3

so khach mua tai quay la 3

## 3. y tuong xu ly

ta tao danh sach result de luu ket qua

i la vi tri dang xet trong danh sach app

j la vi tri dang xet trong danh sach counter

so sanh gio cua hai khach dang dung

neu gio ben app nho hon hoac bang gio ben quay thi them khach ben app vao result

neu khong thi them khach ben quay vao result

sau moi lan them thi tang chi so cua danh sach vua lay khach

khi mot danh sach da het thi dua tat ca phan tu con lai cua danh sach kia vao result

## 4. chay thu cong tung vong lap

ban dau i = 0 va j = 0

vong 1

app co gio 07:05 va ma V512

counter co gio 07:05 va ma V108

hai gio bang nhau nen uu tien app

them V512 vao result

tang i len 1

vong 2

app co gio 07:20 va ma V430

counter co gio 07:05 va ma V108

gio ben counter som hon

them V108 vao result

tang j len 1

vong 3

app co gio 07:20 va ma V430

counter co gio 07:40 va ma V220

gio ben app som hon

them V430 vao result

tang i len 2

vong 4

app co gio 08:00 va ma V601

counter co gio 07:40 va ma V220

gio ben counter som hon

them V220 vao result

tang j len 2

vong 5

app co gio 08:00 va ma V601

counter co gio 09:10 va ma V305

gio ben app som hon

them V601 vao result

tang i len 3

luc nay danh sach app da het

vong while cuoi cung dua V305 con lai ben counter vao result

ket qua cuoi cung la V512 V108 V430 V220 V601 V305

## 5. giai thich cac phan chinh

B1 khoi tao result de chua ket qua

B2 khoi tao i va j bang 0 de bat dau tu phan tu dau tien cua moi danh sach

B3 vong while chay khi ca hai danh sach van con phan tu

B4 cau if so sanh gio va uu tien app neu hai gio bang nhau

B5 hai vong while cuoi dua het phan tu con lai vao result

neu thieu mot trong hai vong while cuoi thi co the bi mat khach

vi du neu chi lay het ben app ma quen lay phan tu con lai ben counter thi se mat ma V305

## 6. vi sao so sanh duoc gio

moi gio duoc viet theo dang HH:MM

vi vay co the so sanh chuoi gio theo thu tu tu dien

neu hai gio bang nhau thi dieu kien <= dung va khach ben app duoc them truoc

## 7. so phep so sanh va do phuc tap

voi du lieu mau vong while chinh thuc hien 5 lan so sanh gio

moi khach duoc dua vao result dung mot lan

neu app co n phan tu va counter co m phan tu thi thoi gian chay la O(n + m)

danh sach result can toi da n + m phan tu nen bo nho phu la O(n + m)

khong nen dung pop(0) de lay phan tu dau vi moi lan pop(0) co the phai dich chuyen cac phan tu con lai

dung hai chi so i va j giup moi buoc chi di chuyen den phan tu tiep theo

## 8. kiem thu

da viet 6 truong hop kiem thu

1. tron hai danh sach co du lieu
2. hai khach cung gio thi uu tien app
3. ca hai danh sach rong
4. danh sach app rong
5. danh sach counter rong
6. kiem tra khong lam thay doi danh sach goc

chay kiem thu bang lenh

python -m pytest -q test_len_xe.py
