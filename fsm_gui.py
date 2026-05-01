import tkinter as tk


fsm = {
    "S0": {"0": "S1", "1": "S0"},
    "S1": {"0": "S2", "1": "S0"},
    "S2": {"0": "S2", "1": "S1"}
}


current_state = "S0"


def transition(input_value):
    global current_state

    previous_state = current_state
    next_state = fsm[current_state][input_value]
    current_state = next_state


    state_label.config(text=f"Current State: {current_state}")


    history_box.insert(tk.END,
                       f"{previous_state} --{input_value}--> {next_state}\n")
    history_box.see(tk.END)


def reset():
    global current_state

    current_state = "S0"
    state_label.config(text="Current State: S0")

    history_box.insert(tk.END, "System reset to S0\n")
    history_box.see(tk.END)



root = tk.Tk()
root.title("FSM Simulator")
root.geometry("400x350")


state_label = tk.Label(root,
                       text="Current State: S0",
                       font=("Arial", 16))
state_label.pack(pady=10)


btn0 = tk.Button(root,
                 text="Input 0",
                 width=15,
                 command=lambda: transition("0"))
btn0.pack(pady=5)

btn1 = tk.Button(root,
                 text="Input 1",
                 width=15,
                 command=lambda: transition("1"))
btn1.pack(pady=5)


reset_btn = tk.Button(root,
                      text="Reset",
                      width=15,
                      command=reset)
reset_btn.pack(pady=10)


history_label = tk.Label(root,
                         text="Transition History:",
                         font=("Arial", 12))
history_label.pack()


history_box = tk.Text(root,
                      height=8,
                      width=40)
history_box.pack(pady=5)


root.mainloop()
