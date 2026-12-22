# Dùng chung cho 20 chủ đề số 1
from chung import *
from giai import L, dan
BANG = [CAM, BACHA, '#1398C7', SAN, XANH, '#3B4392', VANG, '#E0322B', TIM, '#C8388B']
def dat_(so): return BANG[(so - 1) % 10]
TRUONG, LAMSANG = 'Ở trường', 'Đi lâm sàng'
XANHN, HONG, KEM, TIMN, LAMN, LAN = 'mau:#CFE3E6', 'mau:#F3D6CF', 'mau:#F3DDB8', 'mau:#EFE0EC', 'mau:#CFDCEB', 'mau:#BFDDE0'   # nền trơn
TIA = 'tia:#8FA8D8,#B4C6E8'
D0, X0, V0 = '#C8402F', '#2F6C96', '#A8682E'     # màu tiếng động
def nho(a): return lambda o: a(o)
