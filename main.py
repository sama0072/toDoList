import tkinter as tk

unique_words = set()

def add_words():
	text = entry.get().strip().lower()
	words = text.split()

	for word in words:
		unique_words.add(word)

	result_label.config(text = f"Total Unique Words: {len(unique_words)}")

root = tk.Tk()
root.title = ("Unique Word Collector")

prompt_label = tk.Label(root, text = "Paste a paragraph here:")
entry = tk.Entry(root, width=50)
prompt_label.pack()
entry.pack()

add_button = tk.Button(root, text = "Add Words", comman = add_words)
result_label = tk.Label(root,text = "")
add_button.pack()
result_label.pack()

root.mainloop()