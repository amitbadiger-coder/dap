import wikipediaapi
from tkinter import Text, END, FLAT, WORD, CENTER
from PIL import Image, ImageTk
import action
import Speech_to_text
import pyttsx3
import customtkinter as ctk

# Setup customtkinter
ctk.set_appearance_mode("dark")  # Dark mode
ctk.set_default_color_theme("blue")

# Create main window
root = ctk.CTk()
root.title("🤖 THE BUDDY")
root.geometry("950x700")
root.resizable(True, True)
root.configure(fg_color="#0f0f0f")

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# --- Wikipedia Info ---
def get_wikipedia_info(person_name):
    wiki = wikipediaapi.Wikipedia(
        language='en',
        user_agent="THE BUDDY/1.0 (amitbadiger26@gmail.com)"
    )
    page = wiki.page(person_name)
    if not page.exists():
        return "Sorry, I couldn't find any information about that person."
    return page.summary

# --- Top Title Frame ---
frame = ctk.CTkFrame(root, fg_color="#0f0f0f")
frame.grid(row=0, column=0, padx=20, pady=10, sticky="n")

text_label = ctk.CTkLabel(frame, text="THE BUDDY", font=("Consolas", 22, "bold"), text_color="#3b82f6")
text_label.pack(pady=10)

# --- Assistant Image ---
try:
    img = Image.open("image/assistant.jpg").resize((280, 280))
    image = ImageTk.PhotoImage(img)
    image_label = ctk.CTkLabel(root, image=image, text="")
    image_label.image = image
    image_label.grid(row=1, column=0, padx=20, pady=20)
except Exception as e:
    print("Image error:", e)

# --- Chat Area ---
text = Text(root, font=("Consolas", 12), bg="#1e1e1e", fg="#ffffff", bd=0, relief=FLAT, wrap=WORD)
text.grid(row=2, column=0, padx=20, pady=20, sticky="nsew")

# --- Input Field ---
entry = ctk.CTkEntry(root, font=("Consolas", 12), text_color="white", fg_color="#1e1e1e", justify=CENTER, corner_radius=15)
entry.grid(row=3, column=0, padx=20, pady=10, sticky="ew")

# --- Thinking Label (optional animation placeholder) ---
thinking_label = ctk.CTkLabel(root, text="🤖 Thinking...", font=("Consolas", 12), text_color="gray", fg_color="transparent")
thinking_label.grid(row=4, column=0, padx=20, pady=10, sticky="n")
thinking_label.grid_forget()

# --- Voice Button Function ---
def ask():
    user_val = Speech_to_text.speech_to_text()
    if user_val.strip():
        text.insert(END, '🧑 You: ' + user_val + "\n")
        if "tell me about" in user_val.lower():
            person_name = user_val.lower().replace("tell me about", "").strip()
            if person_name:
                wikipedia_info = get_wikipedia_info(person_name)
                text.insert(END, "🤖 Buddy: " + wikipedia_info + "\n")
                speak(wikipedia_info)
            else:
                msg = "I didn't catch the name. Please specify the person."
                text.insert(END, "🤖 Buddy: " + msg + "\n")
                speak(msg)
        else:
            bot_val = action.Action(user_val)
            if bot_val:
                text.insert(END, "🤖 Buddy: " + str(bot_val) + "\n")
                speak(bot_val)
            else:
                msg = "I couldn't understand. Try again."
                text.insert(END, "🤖 Buddy: " + msg + "\n")
                speak(msg)
        thinking_label.grid_forget()

# --- Text Button Function ---
def send():
    user_val = entry.get()
    if user_val.strip():
        text.insert(END, '🧑 You: ' + user_val + "\n")
        if "tell me about" in user_val.lower():
            person_name = user_val.lower().replace("tell me about", "").strip()
            if person_name:
                wikipedia_info = get_wikipedia_info(person_name)
                text.insert(END, "🤖 Buddy: " + wikipedia_info + "\n")
                speak(wikipedia_info)
            else:
                msg = "I didn't catch the name. Please specify the person."
                text.insert(END, "🤖 Buddy: " + msg + "\n")
                speak(msg)
        else:
            bot_val = action.Action(user_val)
            if bot_val:
                text.insert(END, "🤖 Buddy: " + str(bot_val) + "\n")
                speak(bot_val)
            else:
                msg = "I couldn't understand. Try again."
                text.insert(END, "🤖 Buddy: " + msg + "\n")
                speak(msg)
        entry.delete(0, END)

# --- Clear Button ---
def delete_text():
    text.delete('1.0', END)

# --- Buttons Row ---
button_frame = ctk.CTkFrame(root, fg_color="transparent")
button_frame.grid(row=5, column=0, padx=20, pady=20, sticky="ew")

btn_style = {
    "corner_radius": 10,
    "width": 120,
    "height": 40,
    "fg_color": "#3b82f6",
    "hover_color": "#60a5fa",
    "text_color": "#ffffff",
    "font": ("Consolas", 10, "bold")
}

ctk.CTkButton(button_frame, text="🎙 ASK", command=ask, **btn_style).grid(row=0, column=0, padx=10)
ctk.CTkButton(button_frame, text="🗑 DELETE", command=delete_text, **btn_style).grid(row=0, column=1, padx=10)
ctk.CTkButton(button_frame, text="📤 SEND", command=send, **btn_style).grid(row=0, column=2, padx=10)

# Stretch main layout
root.grid_rowconfigure(2, weight=1)
root.grid_columnconfigure(0, weight=1)

# --- Run App ---
root.mainloop()
 