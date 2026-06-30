import turtle
#استدعيت المكتبه اللي بتعمل اشكال
wind=turtle.Screen()
#عملت نافذه
wind.title("ping pong")
#كتبت العنوان 
wind.bgcolor("green")
#لونت الخلفيه
wind.setup(width=800, height=600)
#حجم النافذه
wind.tracer(0)
#تحديث النافذه
madrb1=turtle.Turtle()
madrb1.speed(0)
#عملت المضرب واحد انو يترسم ف سرعه 0 يعني بعد كل تحديث يترسم بسرعه
madrb1.shape("square")
#عملت شكل المضرب
madrb1.color("black")
#لون المضرب
madrb1.shapesize(stretch_wid=5, stretch_len=1)
#حجم المضرب
madrb1.penup()
#منع المضرب من رسم خطوط
madrb1.goto(-350, 0)
#مكان المضرب
madrb2=turtle.Turtle()
madrb2.speed(0)
#عملت المضرب واحد انو يترسم ف سرعه 0 يعني بعد كل تحديث يترسم بسرعه
madrb2.shape("square")
#عملت شكل المضرب
madrb2.color("black")
#لون المضرب
madrb2.shapesize(stretch_wid=5, stretch_len=1)
#حجم المضرب
madrb2.penup()
#منع المضرب من رسم خطوط
madrb2.goto(350, 0)
#مكان المضرب
pall=turtle.Turtle()
pall.speed(0)
#عملت الكوره انو يترسم ف سرعه 0 يعني بعد كل تحديث
pall.shape("circle")
#عملت شكل الكوره
pall.color("white")
#لون الكوره
pall.penup()
#منع الكوره من رسم خطوط
pall.goto(0,0)
#مكان الكوره
pall.dx=.3
#سرعه الكوره في الاتجاه السيني
pall.dy=.3
#سرعه الكوره في الاتجاه الصادي       
pall.dx=-.3
#عكس اتجاه الكوره في الاتجاه السيني
pall.dy=-.3
#عكس اتجاه الكوره في الاتجاه الصادي
score=turtle.Turtle()
#عملت متغير اسمه score وده هيكون عدد النقاط بتاع اللاعب
score.speed(0)
#سرعه تحديث النافذه
score.color("white")
#لون النقاط
score.penup()
#منع النقاط من رسم خطوط
score.hideturtle()
#اخفي النقاط
score.goto(0, 260)
#مكان النقاط
score.write("Player 1: 0  Player 2: 0", align="center", font=("Courier", 24, "normal"))
#كتابة النقاط
score1=0
#عدد نقاط اللاعب الاول
score2=0
#عدد نقاط اللاعب التاني
def up1():
    y=madrb1.ycor()
    #اخد الاحداثي بتاع المضرب
    y+=20
    #زودت الاحداثي بتاع المضرب
    madrb1.sety(y)
    #حطيت الاحداثي الجديد للمضرب
def down1():
    y=madrb1.ycor()
    #اخد الاحداثي بتاع المضرب
    y-=20
    #نقصت الاحداثي بتاع المضرب
    madrb1.sety(y)
    #حطيت الاحداثي الجديد للمضرب
def up2():
    y=madrb2.ycor()
    #اخد الاحداثي بتاع المضرب
    y+=20
    #زودت الاحداثي بتاع المضرب
    madrb2.sety(y)
    #حطيت الاحداثي الجديد للمضرب
def down2():
    y=madrb2.ycor()
    #اخد الاحداثي بتاع المضرب
    y-=20
    #نقصت الاحداثي بتاع المضرب
    madrb2.sety(y)
    #حطيت الاحداثي الجديد للمضرب    
wind.listen()
wind.onkeypress(up1, "w")
wind.onkeypress(down1, "s")
wind.onkeypress(up2, "Up")
wind.onkeypress(down2, "Down")
while True:
    #دائره اللعبه  (يعني اللعبه م هتقف الا لما الانون يعطل)
    wind.update()
    #كل مره هتحدث النافذه
    pall.setx(pall.xcor()+pall.dx)
    #تحريك الكوره في الاتجاه السيني
    pall.sety(pall.ycor()+pall.dy)
    #تحريك الكوره في الاتجاه الصادي
    if pall.ycor()>290:
        #لو الكوره وصلت للحد الاعلي
        pall.sety(290)
        #خلي الكوره في الحد الاعلي
        pall.dy*=-1
        #عكس اتجاه الكوره في الاتجاه الصادي
    if pall.ycor()<-290:
        #لو الكوره وصلت للحد السفلي
        pall.sety(-290)
        #خلي الكوره في الحد السفلي
        pall.dy*=-1
        #عكس اتجاه الكوره في الاتجاه الصادي
    if pall.xcor()>390:
        #لو الكوره وصلت للحد اليمين
        pall.goto(0,0)
        #خلي الكوره في المنتصف
        pall.dx*=-1
        #عكس اتجاه الكوره في الاتجاه السيني
        score1+=1
        #زودت عدد نقاط اللاعب الاول
        score.clear()
        score.write(f"Player 1: {score1}  Player 2: {score2}", align="center", font=("Courier", 24, "normal"))
    if pall.xcor()<-390:
        #لو الكوره وصلت للحد الشمال
        pall.goto(0,0)
        #خلي الكوره في المنتصف
        pall.dx*=-1
        #عكس اتجاه الكوره في الاتجاه السيني
        score2+=1
        #زودت عدد نقاط اللاعب التاني
        score.clear()
        score.write(f"Player 1: {score1}  Player 2: {score2}", align="center", font=("Courier", 24, "normal"))
    if (pall.xcor()>340 and pall.xcor()<350) and (pall.ycor()<madrb2.ycor()+50 and pall.ycor()>madrb2.ycor()-50):
        #لو الكوره وصلت للمضرب اليمين
        pall.setx(340)
        #خلي الكوره في الحد اليمين
        pall.dx*=-1
        #عكس اتجاه الكوره في الاتجاه السيني
       
        

    if (pall.xcor()<-340 and pall.xcor()>-350) and (pall.ycor()<madrb1.ycor()+50 and pall.ycor()>madrb1.ycor()-50):
        #لو الكوره وصلت للمضرب الشمال
        pall.setx(-340)
        #خلي الكوره في الحد الشمال
        pall.dx*=-1
        #عكس اتجاه الكوره في الاتجاه السيني
