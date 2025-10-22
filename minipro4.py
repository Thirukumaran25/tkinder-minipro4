import tkinter as tk
from tkinter import ttk

def submit_feedback():
    # Get content from the Text widget
    feedback = feedback_text.get("1.0", tk.END).strip()
    
    if feedback:
        # Display the feedback in the label
        feedback_display.config(text=f"Submitted Feedback:\n{feedback}")
    else:
        feedback_display.config(text="No feedback provided.")

def clear_feedback():
    # Clear the Text widget only
    feedback_text.delete("1.0", tk.END)

# Create main window
root = tk.Tk()
root.title("Multi-line Feedback Form")
root.geometry("400x400")

# Label for instructions
ttk.Label(root, text="Please provide your feedback below:").pack(pady=10)

# Text widget for multi-line input
feedback_text = tk.Text(root, height=8, width=40, wrap='word')
feedback_text.pack(padx=10, pady=5)

# Frame for buttons
button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

# Submit button
submit_button = ttk.Button(button_frame, text="Submit", command=submit_feedback)
submit_button.pack(side=tk.LEFT, padx=5)

# Clear button
clear_button = ttk.Button(button_frame, text="Clear", command=clear_feedback)
clear_button.pack(side=tk.LEFT, padx=5)

# Label to display submitted feedback
feedback_display = ttk.Label(root, text="", wraplength=350, justify="left")
feedback_display.pack(pady=10)

# Run the app
root.mainloop()
