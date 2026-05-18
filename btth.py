import random
print('--- quản lý bệnh nhân ---')
ten = input('nhập tên: ')
gioi_tinh = input('nhập giới tính: ')
while gioi_tinh != 'nam' and gioi_tinh != 'nữ':
    print('giới tính không hợp lệ')
    gioi_tinh = input('nhập lại giới tính: ').lower()
    # giới tính nữ hoặc nam, không có gay, lgbt 
nam_sinh = int(input('nhập năm sinh: '))
sdt = input('nhập số điện thoại: ')
while len(sdt) != 10 or sdt[0] != '0' or sdt.isdigit() == False:
    print('số điện thoại không hợp lệ')
    sdt = input('nhập lại số điện thoại: ')
    # điều kiện để số điện thoại đủ 10 số và số 0 ở đầu và là số
email = input('nhập email: ')
trieu_chung = input('nhập triệu chứng: ')
chi_phi = float(input('nhập chi phí khám: '))
so_ngau_nhien = random.randint(100, 999)
ma_bn = 'BN' + str(nam_sinh) + str(so_ngau_nhien)

print('\n--- thẻ bệnh nhân ---')
print('mã bn:', ma_bn)
print('tên:', ten, type(ten))
print('giới tính:', gioi_tinh, type(gioi_tinh))
print('năm sinh:', nam_sinh, type(nam_sinh))
print('sđt:', sdt, type(sdt))
print('email:', email, type(email))
print('triệu chứng:', trieu_chung, type(trieu_chung))
print('chi phí:', chi_phi, type(chi_phi))