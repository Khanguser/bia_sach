from guizero import App, Box, Picture
app = App(title="Bìa sách", bg="black", width=500, height=600)
Box = Box(app, layout="grid")
image_3 = Picture(Box, image="image/dia_nguc.jpg", width=300, height=350, grid=[0, 0, 1, 2])
image_1 = Picture(Box, image="image/dia_nguc2.jpg", width=300, height=350, grid=[1, 0])
image_2 = Picture(Box, image="image/dia_nguc2.jpg", width=300, height=350, grid=[1, 1])
app.display()