import tkinter as tk
import threading
import time
import random


class Ball(threading.Thread):
    def __init__(self, canvas, x, y, size, color, speed_x, speed_y):
        super().__init__()
        self.canvas = canvas
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.running = True
        self.ball_id = canvas.create_oval(x, y, x + size, y + size, fill=color)

    def run(self):
        while self.running:
            self.x += self.speed_x
            self.y += self.speed_y

            # Отскок от границ
            if self.x <= 0 or self.x >= self.canvas.winfo_width() - self.size:
                self.speed_x = -self.speed_x
            if self.y <= 0 or self.y >= self.canvas.winfo_height() - self.size:
                self.speed_y = -self.speed_y

            # Обновляем позицию на холсте
            self.canvas.coords(self.ball_id, self.x, self.y, self.x + self.size, self.y + self.size)

            time.sleep(0.03)  # Задержка для плавности анимации

    def stop(self):
        self.running = False


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Движущиеся объекты в потоках")
        self.root.geometry("800x600")

        self.canvas = tk.Canvas(root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Создаем три шарика с разными параметрами
        self.balls = [
            Ball(self.canvas, 100, 100, 40, "red", 4, 3),
            Ball(self.canvas, 300, 300, 30, "blue", -3, 4),
            Ball(self.canvas, 500, 200, 50, "green", 5, -2)
        ]

        # Кнопка для запуска
        self.start_button = tk.Button(root, text="Запуск", command=self.start_balls)
        self.start_button.pack(side=tk.LEFT, padx=10, pady=10)

        # Кнопка для остановки
        self.stop_button = tk.Button(root, text="Остановить", command=self.stop_balls)
        self.stop_button.pack(side=tk.RIGHT, padx=10, pady=10)

        # Обработка закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def start_balls(self):
        for ball in self.balls:
            ball.start()

    def stop_balls(self):
        for ball in self.balls:
            ball.stop()

    def on_close(self):
        self.stop_balls()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()