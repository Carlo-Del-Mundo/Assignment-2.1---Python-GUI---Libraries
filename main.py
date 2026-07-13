# We are going to create an AI assistant that is local to us, and does not phone home.
# Let's start with importing the libraries we need
import tkinter as tk  # This is the library that allows us to create a UI for our AI assistant
from tkinter import (
    scrolledtext,
)  # This is the library that allows us to create a scrollable text area in our UI
from llama_cpp import (
    Llama,
)  # This is the library that allows us to run LLaMA models locally on our machine

# initialize language model
# We are going to use the LLaMA model for our AI assistant.
llm = Llama(
    model_path="Dolphin3.0-Llama3.1-8B_Q5_K_M.gguf",
    n_ctx=2048,  # This is context window size
    n_threads=3,  # This is the number of threads to use for inference
    verbose=True,
)  # This will tell us in the command line what's going on


# Let's write code to send each prompt message from user to LLM model
def send_message():
    user_input = entry.get()  # Get input message
    if not user_input.strip():  # Don't send empty messages
        return  # exits function and does nothing

    # Clear the entry field after getting the input
    entry.delete(0, tk.END)

    # Let's display user's message to the chat window
    chat_display.config(state=tk.NORMAL)  # Make the chat display editable
    chat_display.insert(tk.END, f"User: {user_input}\n\n")
    chat_display.config(state=tk.DISABLED)  # Make the chat display read-only again

    # Now let's send the user input to LLM
    # Then stuff the response into a variable called response
    response = llm(
        f"User: {user_input}\nChippy : ",
        max_tokens=1024,
        stop=["User: "],  # This tells our model when to stop generating text
        echo=False,  # tells our model not to echo the prompt back to us in the response
    )

    # Now we got the response from our local LLM model
    # let's display it in our chat window
    chat_display.config(state=tk.NORMAL)  # Make the chat display editable
    chat_display.insert(tk.END, f"Chippy : {response['choices'][0]['text']}\n\n\n")
    chat_display.config(state=tk.DISABLED)  # Make the chat display read-only again
    chat_display.see(tk.END)


def on_closing():
    root.destroy()


# Main Window
root = tk.Tk()
root.title("Chippy")  # Title for UI window
root.geometry("800x800")  # Set the size of the window
root.minsize(500, 500)  # Set the minimum size of the window
root.config(bg="#1A1A1A")  # Set the background color of the window

root.grid_columnconfigure(0, weight=1)  # make our entry field responsive
root.grid_columnconfigure(1, weight=0)  # send column not to expand
root.grid_columnconfigure(2, weight=0)  # exit button not to expand

root.grid_rowconfigure(0, weight=1)  # chat display window to expand
root.grid_rowconfigure(1, weight=0)  # input and buttons row not to expand

# Chat display or text area for displaying conversation
chat_display = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    height=20,
    bg="#000000",
    fg="#39FF14",
    font=("Courier", 12),
    highlightbackground="#008f11",
    highlightcolor="#008f11",
    highlightthickness=0.5,
    bd=0,
    relief="flat",
)

chat_display.grid(row=0, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")
# Make the chat display read-only to prevent user from editing it
chat_display.config(state=tk.DISABLED)

# Textbox for user input
entry = tk.Entry(
    root,
    bg="#1A1A1A",
    fg="#39FF14",
    highlightbackground="#008f11",
    highlightcolor="#008f11",
    highlightthickness=0.5,
    bd=0,
    relief="flat",
)
entry.grid(row=1, column=0, padx=(10, 5), pady=10, sticky="ew")

# Buttons for sending message
send_button = tk.Button(root, text="Send", command=send_message)
send_button.grid(row=1, column=1, padx=5, pady=10, sticky="ew")

# Button for exiting the application
exit_button = tk.Button(root, text="Exit", command=on_closing)
exit_button.grid(row=1, column=2, padx=(5, 10), pady=10, sticky="ew")

# Bind the Return key to send message function
root.bind("<Return>", lambda e: send_message())
root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()

print("Cleaning up resources... and exiting")
del llm
print("Clean up is complete")
