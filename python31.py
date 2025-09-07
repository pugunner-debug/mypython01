def pugunner() :
    print('+++++++++++++++++++++++')
    print(' Calucator of Circle')
    print('+++++++++++++++++++++++')


def inputRadius() :
    radius = float(input('ป้อนรัศมีวงกลม : '))
    return radius


def calArea(radius) :
    area = 3.14 * radius * radius
    line = 2 * 3.14 * radius
    return area, line

def showAreaAndLine() :
    radius = inputRadius()
    area, line = calArea(radius)
    print('+++++++++++++++++++++++')
    print(f'พื้นที่วงกลม : {area:,.2f} ')
    print(f'เส้นรอบวงกลม : {line:,.2f} ')
    print('+++++++++++++++++++++++')


pugunner()
showAreaAndLine()