import tkinter as tk
from tkinter import messagebox, ttk
from quiz_data import quiz_data
import random

# Embaralhar as perguntas
random.shuffle(quiz_data)

# exibir a pergunta e as opções
def show_question():
    question = quiz_data[current_question]
    qs_label.config(text=question["question"])

    # Exibir as opções nos botões
    choices = question["choices"]
    for i in range(4):
        choice_btns[i].config(text=choices[i], state="normal")  

    # Desativar o botão próximo
    feedback_label.config(text="")
    next_btn.config(state="disabled")

# Função para verificar a resposta selecionada
def check_answer(choice):
    question = quiz_data[current_question]
    selected_choice = choice_btns[choice].cget("text")

    if selected_choice == question["answer"]:
        global score
        score += 1
        score_label.config(text="Nível de Nerdice: {}/10".format(score))
        feedback_label.config(text="Acertou!", foreground="green")
    else:
        feedback_label.config(text="Errou!", foreground="red")

    for button in choice_btns:
        button.config(state="disabled")
    next_btn.config(state="normal")

# Avançar para a próxima pergunta
def next_question():
    global current_question
    current_question += 1

    if current_question < 10 and current_question < len(quiz_data):
        show_question()
    else:
        end_quiz()

# Encerrar o quiz e mostrar a pontuação final
def end_quiz():
    global score
    if score <= 3:
        message = "Pequeno Padawan, precisa ver mais filmes!"
    elif score <= 6:
        message = "Jovem Jedi, ainda há muito a aprender!"
    elif score <= 8:
        message = "Cavaleiro Jedi, a luta foi boa, mas pode melhorar!"
    elif score == 9:
        message = "Mestre Jedi, detentor de um grande conhecimento"
    else:
        message = "Mestre Yoda é você?"

    messagebox.showinfo("Quiz terminou", f"Nível de Nerdice: {score}/10\n{message}")
    root.destroy()

# Janela principal
root = tk.Tk()
root.title("Quiz App")
root.geometry("600x500")

# Posição das perguntas
qs_label = ttk.Label(
    root,
    anchor="center",
    wraplength=500,
    padding=10
)
qs_label.pack(pady=10)

# Os botões de escolha
choice_btns = []
for i in range(4):
    button = ttk.Button(
        root,
        command=lambda i=i: check_answer(i)
    )
    button.pack(pady=5)
    choice_btns.append(button)

# Mensagem de retorno
feedback_label = ttk.Label(
    root,
    anchor="center",
    padding=10
)
feedback_label.pack(pady=10)

# Inicio da pontuação
score = 0

# Marcador de pontuação
score_label = ttk.Label(
    root,
    text="Nível de Nerdice: 0/10",
    anchor="center",
    padding=10
)
score_label.pack(pady=10)

# Botão próximo
next_btn = ttk.Button(
    root,
    text="Próximo",
    command=next_question,
    state="disabled"
)
next_btn.pack(pady=10)

# Indice da pergunta atual
current_question = 0

# Mostrar a primeira pergunta
show_question()

# Loop de eventos principal
root.mainloop()

