import tkinter as tk

# Sample ticket database
tickets = {
    "T1001": {"name": "John Doe", "used": False},
    "T1002": {"name": "Jane Smith", "used": False},
    "T1003": {"name": "Alex Kim", "used": True},
    "T1004": {"name": "Sara Lee", "used": False}
}


def verify_ticket():
    ticket_id = entry.get().strip().upper()

    # OBSERVE
    status_label.config(text="Observing ticket...", fg="blue")
    root.update()

    # THINK
    if ticket_id not in tickets:
        status_label.config(
            text="❌ Invalid Ticket\nAccess Denied",
            fg="red"
        )
        return

    if tickets[ticket_id]["used"]:
        status_label.config(
            text="⚠ Duplicate Ticket\nAlready Used",
            fg="orange"
        )
        return

    # ACT
    tickets[ticket_id]["used"] = True

    status_label.config(
        text=f"✅ Access Granted\nWelcome {tickets[ticket_id]['name']}",
        fg="green"
    )


root = tk.Tk()
root.title("Smart Event Agent")
root.geometry("500x350")

title = tk.Label(
    root,
    text="🎟 Smart Event Agent",
    font=("Arial", 20, "bold")
)
title.pack(pady=15)

diagram_label = tk.Label(
    root,
    text="Observe ➜ Think ➜ Act",
    font=("Arial", 12, "italic")
)
diagram_label.pack()

tk.Label(
    root,
    text="Enter Ticket ID:"
).pack(pady=10)

entry = tk.Entry(
    root,
    width=25,
    font=("Arial", 12)
)
entry.pack()

verify_button = tk.Button(
    root,
    text="Verify Ticket",
    command=verify_ticket,
    font=("Arial", 11)
)
verify_button.pack(pady=15)

status_label = tk.Label(
    root,
    text="Ready for verification",
    font=("Arial", 14)
)
status_label.pack(pady=20)

sample = tk.Label(
    root,
    text="Sample IDs:\nT1001, T1002, T1004 = Valid\nT1003 = Already Used",
    fg="gray"
)
sample.pack()

root.mainloop()