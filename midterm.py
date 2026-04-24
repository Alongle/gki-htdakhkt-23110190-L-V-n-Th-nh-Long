import string
from collections import Counter
import random
import time
import matplotlib.pyplot as plt


# =========================
# BÀI 1: TO-DO LIST
# =========================
def todo_list():
    tasks = []

    try:
        n = int(input("Nhập số lượng công việc: "))
    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
        return

    for i in range(n):
        task = input(f"Nhập công việc {i+1}: ")
        tasks.append(task)

    print("\nDanh sách công việc:")
    with open("todo_list.txt", "w", encoding="utf-8") as f:
        for i, task in enumerate(tasks, 1):
            line = f"{i}. {task}"
            print(line)
            f.write(line + "\n")

    print("Đã lưu vào file todo_list.txt\n")


# =========================
# BÀI 2: PHÂN TÍCH VĂN BẢN
# =========================
def tach_tu(text):
    for p in string.punctuation:
        text = text.replace(p, "")
    return text.split()


def phan_tich_van_ban():
    text = input("Nhập đoạn văn: ")

    words = tach_tu(text)
    total_words = len(words)

    words_lower = [w.lower() for w in words]
    counter = Counter(words_lower)

    most_common_word, freq = counter.most_common(1)[0]

    print("\nDanh sách từ:", words)
    print("Tổng số từ:", total_words)
    print("Từ xuất hiện nhiều nhất:", most_common_word, f"({freq} lần)\n")


# =========================
# BÀI 3: TÍNH BMI
# =========================
def tinh_bmi():
    try:
        weight = float(input("Nhập cân nặng (kg): "))
        height = float(input("Nhập chiều cao (m): "))

        bmi = weight / (height ** 2)

        print(f"BMI = {bmi:.2f}")

        if bmi < 18.5:
            print("Phân loại: Gầy")
        elif 18.5 <= bmi < 24.9:
            print("Phân loại: Bình thường")
        else:
            print("Phân loại: Thừa cân")

    except ValueError:
        print("Lỗi: Vui lòng nhập số hợp lệ!")
    except ZeroDivisionError:
        print("Lỗi: Chiều cao không được bằng 0!")

    print()


# =========================
# BÀI 4: HANGMAN
# =========================
def hangman():
    words = ["python", "apple", "river"]
    word = random.choice(words)

    guessed = ["_"] * len(word)
    wrong_attempts = 0
    max_wrong = 5

    start_time = time.time()

    print("\nTừ cần đoán:", " ".join(guessed))

    while wrong_attempts < max_wrong and "_" in guessed:
        guess = input("Đoán 1 chữ cái: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Vui lòng nhập 1 chữ cái!")
            continue

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            wrong_attempts += 1
            print(f"Sai! Còn {max_wrong - wrong_attempts} lượt")

        print(" ".join(guessed))

    end_time = time.time()

    with open("game_result.txt", "w", encoding="utf-8") as f:
        if "_" not in guessed:
            print("Bạn thắng!")
            f.write(f"Thắng - Thời gian: {end_time - start_time:.2f} giây")
        else:
            print("Bạn thua! Từ đúng là:", word)
            f.write(f"Thua - Số lượt sai: {wrong_attempts}")

    print("Đã lưu kết quả vào game_result.txt\n")


# =========================
# BÀI 5: QUẢN LÝ KHO
# =========================
def quan_ly_kho():
    kho = {'Balo': 150, 'Tui xach': 80, 'Vali': 120}

    try:
        vi_da = int(input("Nhập số lượng Ví da: "))
    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
        return

    kho['Vi da'] = vi_da
    kho['Balo'] -= 30

    print("\nDữ liệu kho:", kho)

    labels = list(kho.keys())
    sizes = list(kho.values())

    plt.figure()
    plt.pie(sizes, labels=labels, autopct='%1.1f%%')
    plt.title("Tỷ trọng hàng trong kho")
    plt.show()


# =========================
# MENU CHÍNH
# =========================
def main():
    while True:
        print("===== MENU =====")
        print("1. To-do List")
        print("2. Phân tích văn bản")
        print("3. Tính BMI")
        print("4. Hangman")
        print("5. Quản lý kho")
        print("0. Thoát")

        choice = input("Chọn bài: ")

        if choice == "1":
            todo_list()
        elif choice == "2":
            phan_tich_van_ban()
        elif choice == "3":
            tinh_bmi()
        elif choice == "4":
            hangman()
        elif choice == "5":
            quan_ly_kho()
        elif choice == "0":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ!\n")


if __name__ == "__main__":
    main()