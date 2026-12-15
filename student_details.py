import tkinter as tk
from tkinter import messagebox, ttk
from pathlib import Path


# Approximate values from the photographed screen. The photo does not contain
# the original font metadata or exact color values.
RED = "#A91F30"
FORM_BLUE = "#8499CC"
BUTTON_TEAL = "#55C4B8"
PAGE_BG = "#D8D9E8"
INPUT_BG = "#E9E8F0"
DARK = "#17151A"
BLACK = "#151515"

FONT = ("Times New Roman", 12, "bold")
TITLE_FONT = ("Times New Roman", 23, "bold")


class StudentDetailsPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1200x760")
        self.root.minsize(950, 650)
        self.root.configure(bg=PAGE_BG)
        self.selected_item = None
        self.all_items = []
        self.fields = {
            "First Name": tk.StringVar(),
            "Last Name": tk.StringVar(),
            "Class": tk.StringVar(value="Select Class"),
            "ID No.": tk.StringVar(),
            "Email": tk.StringVar(),
            "Contact": tk.StringVar(),
            "Date of Birth": tk.StringVar(),
            "Gender": tk.StringVar(value="Select Gender"),
        }
        self.build_page()

    def build_page(self):
        title = tk.Label(
            self.root, text="♙ Student Management System", font=TITLE_FONT,
            bg=RED, fg="#24151A", pady=12
        )
        title.pack(fill="x")

        # Upper section keeps the mascot on the right, like the reference.
        upper = tk.Frame(self.root, bg=PAGE_BG)
        upper.pack(fill="x", padx=18, pady=(10, 4))
        form = tk.Frame(upper, bg=FORM_BLUE, padx=12, pady=12)

        # Black title strip with centered white Manage Student text.
        banner = tk.Label(
            form, text="Manage Student", font=FONT,
            bg=BLACK, fg="white", pady=5
        )
        banner.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 8))

        self.add_text_field(form, "First Name", 1, 0)
        self.add_text_field(form, "Last Name", 1, 1)
        self.add_combo_field(form, "Class", 1, 2,
                             ["Select Class"] + [f"Class {n}" for n in range(1, 13)])
        self.add_text_field(form, "ID No.", 2, 0)
        self.add_text_field(form, "Email", 2, 1)
        self.add_text_field(form, "Contact", 2, 2)
        self.add_text_field(form, "Date of Birth", 3, 0)
        self.add_address_field(form, 3, 1)
        self.add_combo_field(form, "Gender", 3, 2,
                             ["Select Gender", "Female", "Male", "Other"])

        buttons = tk.Frame(form, bg=FORM_BLUE)
        buttons.grid(row=1, column=3, rowspan=3, padx=(14, 3), sticky="nsew")
        self.make_button(buttons, "ADD", self.add_student)
        self.make_button(buttons, "UPDATE", self.update_student)
        self.make_button(buttons, "DELETE", self.delete_student)
        self.make_button(buttons, "CLEAR", self.clear_form)
        for column in range(3):
            form.grid_columnconfigure(column, weight=1, uniform="fields")

        image_path = Path(__file__).with_name("student_mascot.png")
        if image_path.exists():
            self.mascot_image = tk.PhotoImage(file=str(image_path))
            mascot = tk.Label(upper, image=self.mascot_image, bg=PAGE_BG)
            # Pack the image first so the expanding form cannot consume its space.
            mascot.pack(side="right", padx=(12, 0), anchor="center")
        else:
            tk.Label(upper, text="Place student_mascot.png\nnext to this Python file",
                     font=FONT, bg=PAGE_BG, fg=DARK).pack(side="right", padx=12)
        form.pack(side="left", fill="both", expand=True)

        search = tk.Frame(self.root, bg=PAGE_BG)
        search.pack(fill="x", padx=20, pady=8)
        tk.Label(search, text="Search By", font=FONT, bg=PAGE_BG, fg=DARK).pack(side="left")
        self.search_by = tk.StringVar(value="First Name")
        ttk.Combobox(search, textvariable=self.search_by,
                     values=["First Name", "Last Name", "Class", "ID No.", "Email"],
                     state="readonly", width=15, font=FONT).pack(side="left", padx=8)
        self.search_text = tk.StringVar()
        tk.Entry(search, textvariable=self.search_text, font=FONT,
                 bg=INPUT_BG, fg=DARK, relief="flat", width=25).pack(side="left", padx=4)
        self.make_button(search, "Search", self.search_students, side="left")
        self.make_button(search, "Show All", self.show_all, side="left")

        table_frame = tk.Frame(self.root, bg=PAGE_BG)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 18))
        columns = ("first", "last", "class", "id", "email", "contact", "dob", "address", "gender")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings")
        labels = {
            "first": "FIRST NAME", "last": "LAST NAME", "class": "CLASS",
            "id": "ID NO.", "email": "EMAIL ID", "contact": "CONTACT",
            "dob": "D-O-B", "address": "ADDRESS", "gender": "GENDER",
        }
        widths = [105, 105, 90, 80, 155, 105, 100, 145, 85]
        for column, width in zip(columns, widths):
            self.table.heading(column, text=labels[column])
            self.table.column(column, width=width, minwidth=65)
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self.select_student)

        style = ttk.Style()
        style.configure("Treeview", font=("Times New Roman", 10), rowheight=25,
                        background=INPUT_BG, fieldbackground=INPUT_BG)
        style.configure("Treeview.Heading", font=("Times New Roman", 10, "bold"))

    def add_text_field(self, parent, label, row, column):
        frame = tk.Frame(parent, bg=FORM_BLUE)
        frame.grid(row=row, column=column, padx=7, pady=5, sticky="ew")
        tk.Label(frame, text=label, font=FONT, bg=FORM_BLUE, fg=DARK).pack(anchor="w")
        tk.Entry(frame, textvariable=self.fields[label], font=FONT,
                 bg=INPUT_BG, fg=DARK, relief="flat").pack(fill="x", pady=(3, 0), ipady=4)

    def add_combo_field(self, parent, label, row, column, choices):
        frame = tk.Frame(parent, bg=FORM_BLUE)
        frame.grid(row=row, column=column, padx=7, pady=5, sticky="ew")
        tk.Label(frame, text=label, font=FONT, bg=FORM_BLUE, fg=DARK).pack(anchor="w")
        ttk.Combobox(frame, textvariable=self.fields[label], values=choices,
                     state="readonly", font=FONT).pack(fill="x", pady=(3, 0))

    def add_address_field(self, parent, row, column):
        frame = tk.Frame(parent, bg=FORM_BLUE)
        frame.grid(row=row, column=column, padx=7, pady=5, sticky="ew")
        tk.Label(frame, text="Address", font=FONT, bg=FORM_BLUE, fg=DARK).pack(anchor="w")
        self.address_box = tk.Text(frame, height=3, font=FONT, bg=INPUT_BG,
                                   fg=DARK, relief="flat", wrap="word")
        self.address_box.pack(fill="x", pady=(3, 0))

    @staticmethod
    def make_button(parent, text, command, side=None):
        button = tk.Button(parent, text=text, command=command, font=FONT,
                           bg=BUTTON_TEAL, fg=DARK, activebackground="#43AA9F",
                           relief="raised", padx=10, pady=5, cursor="hand2")
        if side:
            button.pack(side=side, padx=5)
        else:
            button.pack(fill="x", pady=5)

    def get_student_data(self):
        data = {name: value.get().strip() for name, value in self.fields.items()}
        data["Address"] = self.address_box.get("1.0", tk.END).strip()
        missing = [name for name in ("First Name", "Last Name", "ID No.") if not data[name]]
        if missing:
            messagebox.showwarning("Missing information", "Please fill in: " + ", ".join(missing))
            return None
        if data["Class"] == "Select Class":
            data["Class"] = ""
        if data["Gender"] == "Select Gender":
            data["Gender"] = ""
        return (data["First Name"], data["Last Name"], data["Class"], data["ID No."],
                data["Email"], data["Contact"], data["Date of Birth"],
                data["Address"], data["Gender"])

    def add_student(self):
        data = self.get_student_data()
        if data:
            self.all_items.append(self.table.insert("", "end", values=data))
            self.clear_form()

    def select_student(self, _event=None):
        selection = self.table.selection()
        if not selection:
            return
        self.selected_item = selection[0]
        row = self.table.item(self.selected_item, "values")
        for name, value in zip(("First Name", "Last Name", "Class", "ID No.",
                                "Email", "Contact", "Date of Birth"), row[:7]):
            self.fields[name].set(value)
        self.address_box.delete("1.0", tk.END)
        self.address_box.insert("1.0", row[7])
        self.fields["Gender"].set(row[8] or "Select Gender")

    def update_student(self):
        if not self.selected_item:
            messagebox.showinfo("Select a student", "Select a student row to update.")
            return
        data = self.get_student_data()
        if data:
            self.table.item(self.selected_item, values=data)
            self.clear_form()

    def delete_student(self):
        if not self.selected_item:
            messagebox.showinfo("Select a student", "Select a student row to delete.")
            return
        self.table.delete(self.selected_item)
        self.all_items.remove(self.selected_item)
        self.clear_form()

    def clear_form(self):
        for name, variable in self.fields.items():
            variable.set("Select Class" if name == "Class" else
                         "Select Gender" if name == "Gender" else "")
        self.address_box.delete("1.0", tk.END)
        self.selected_item = None
        for item in self.table.selection():
            self.table.selection_remove(item)

    def search_students(self):
        query = self.search_text.get().strip().lower()
        index = {"First Name": 0, "Last Name": 1, "Class": 2,
                 "ID No.": 3, "Email": 4}[self.search_by.get()]
        for item in self.table.get_children(""):
            row = self.table.item(item, "values")
            if query in str(row[index]).lower():
                self.table.reattach(item, "", "end")
            else:
                self.table.detach(item)

    def show_all(self):
        for item in self.all_items:
            self.table.reattach(item, "", "end")
        self.search_text.set("")


if __name__ == "__main__":
    window = tk.Tk()
    StudentDetailsPage(window)
    window.mainloop()
