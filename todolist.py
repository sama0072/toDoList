import tkinter as tk

task = []

def toggle_task(task_info):
	task_label = task_info['label']

	if task_info['done']:
		task_label.config(fg = 'black', font = ('TkDefaultFont', 10, 'normal'))
		task_info['done'] = False
	else:
		task_label.config(fg = 'grey', font = ('TkDefaultFont', 10, 'overstrike'))
		task_info['done'] = True

def add_task(event = None):
	task_text = entry.get().strip()
	if task_text == "": return

	task_label = tk.Label(task_frame, text = task_text, anchor = 'w')
	task_label.pack(fill = 'x', pady = 2)

	task_info = {'label': task_label, 'done': False}

	task_label.bind("<Button-1>", lambda event: toggle_task(task_info))

	entry.delete(0, tk.END)

root = tk.Tk()
root.title("Simple Task List")
root.geometry("300x300+200+200")

input_frame = tk.Frame(root)
task_frame = tk.Frame(root)

input_frame.pack()
task_frame.pack(padx = 10, fill = 'x')

entry = tk.Entry(input_frame, width = 35)
add_button = tk.Button(input_frame, text = "Add Task", command = add_task)

entry.focus()

entry.grid(row = 0, column = 0)
add_button.grid(row = 0, column = 1, padx = 5)

entry.bind("<Return>", add_task)

root.mainloop()
