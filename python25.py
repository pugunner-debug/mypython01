# 2. Funtion มี parameter และไม่มี return
# มี parameter คือ มีอะไรในวงเล็บหลังชื่อฟังก์ชั่น
# parameter ถือว่าเป็นตัวแปรประเภทหนึ่ง แต่จะใช้ได้เฉพาะในฟังก์ชั่นนั้นเท่านั้น
# ไม่มี return คือ ไม่มีคำสั่ง return ในฟังก์ชั่น

def sumNumber(aa, bb) :
    print(f'ผลรวมของ {aa} และ {bb} คือ {aa + bb}')
    print('OK นะ เคิ้บ <3')

def averageNumber(n1, n2, n3, n4) :
        
        print(f'ค่าเฉลี่ยของเลข {n1}, {n2}, {n3} และ {n4} คือ {((n1 + n2 + n3 + n4) / 4)}')
        print('เข้าใจตรงกัน...')
sumNumber(10, 20) #ข้อมูลที่ส่งให้พารามิเตอร์ เรียก Argument
sumNumber(111, 222 )
print('-----------------')
averageNumber(10, 20, 32, 10)
print('-----------------')
print('        ^-^')