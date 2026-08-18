import tkinter as tk
from tkinter import messagebox, ttk

# --- CONFIGURATION & STYLING ---
BG_COLOR = "#eaf2f2"
SIDEBAR_COLOR = "#006b75"
HEADER_COLOR = "#005b5c"
BUTTON_COLOR = "#1d828a"
TEXT_COLOR = "white"
CAT_BTN_COLOR = "#dcf2f1"

# --- CATEGORY CONFIGURATION (All 8 Maintenance Modules) ---
MAINTENANCE_CONFIG = {
    "1. Hospital Maintenance": {
        "file": "hospitals.txt",
        "fields": ["Hospital ID", "Hospital Name", "Address", "Contact Number"],
    },
    "2. Specialty Clinic Maintenance": {
        "file": "clinics.txt",
        "fields": ["Clinic ID", "Clinic Name", "Specialty", "Location"],
    },
    "3. Barangay Health Center Maintenance": {
        "file": "health_centers.txt",
        "fields": ["Center ID", "Health Center Name", "Barangay", "Officer in Charge"],
    },
    "4. Doctor Profile Maintenance": {
        "file": "doctors.txt",
        "fields": ["Doctor ID", "Full Name", "Specialization", "Contact Number"],
    },
    "5. Barangay Health Worker Maintenance": {
        "file": "health_workers.txt",
        "fields": ["Worker ID", "Full Name", "Assigned Barangay", "Contact Number"],
    },
    "6. Patient Profile Maintenance": {
        "file": "patient_profiles.txt",
        "fields": ["Patient ID", "Full Name", "Barangay", "Age Group", "Priority Level"],
    },
    "7. Illness Profile Maintenance": {
        "file": "illnesses.txt",
        "fields": ["Illness ID", "Illness Name", "Category", "Severity Level"],
    },
    "8. Priority Profile Maintenance": {
        "file": "priorities.txt",
        "fields": ["Priority ID", "Priority Level", "Description", "Response Time Goal"],
    },
}


# --- PERSISTENT FILE OPERATIONS ---
def load_records_from_file(filename):
    records = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    records.append(parts)
    except FileNotFoundError:
        pass
    return records


def save_records_to_file(filename, records):
    with open(filename, "w") as f:
        for record in records:
            f.write(",".join(record) + "\n")


# --- MAIN APPLICATION CLASS ---
class CentralizedSystemApp:

    def __init__(self, root):
        self.root = root
        self.root.title(
            "Centralized Patient Records and Basic Disease Monitoring System"
        )
        self.root.geometry("980x620")
        self.root.configure(bg=BG_COLOR)

        # Top Header Banner
        header_frame = tk.Frame(root, bg=HEADER_COLOR, height=50)
        header_frame.pack(side="top", fill="x")

        lbl_title = tk.Label(
            header_frame,
            text="CENTRALIZED PATIENT RECORDS AND BASIC DISEASE MONITORING SYSTEM",
            fg=TEXT_COLOR,
            bg=HEADER_COLOR,
            font=("Arial", 11, "bold"),
        )
        lbl_title.pack(pady=12)

        # Body Container
        body_frame = tk.Frame(root, bg=BG_COLOR)
        body_frame.pack(fill="both", expand=True)

        # Left Sidebar Navigation
        sidebar = tk.Frame(body_frame, bg=SIDEBAR_COLOR, width=200)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        lbl_menu = tk.Label(
            sidebar,
            text="MAIN MENU",
            fg=TEXT_COLOR,
            bg=SIDEBAR_COLOR,
            font=("Arial", 10, "bold"),
        )
        lbl_menu.pack(pady=(20, 15))

        btn_style = {
            "font": ("Arial", 9, "bold"),
            "bg": BUTTON_COLOR,
            "fg": TEXT_COLOR,
            "bd": 0,
            "relief": "flat",
            "activebackground": "#146e75",
            "activeforeground": TEXT_COLOR,
            "cursor": "hand2",
        }

        # Menu Buttons (Exit packed sequentially next to others)
        tk.Button(
            sidebar,
            text="File Maintenance",
            command=self.show_file_maintenance,
            **btn_style,
        ).pack(fill="x", padx=15, pady=5, ipady=6)
        tk.Button(
            sidebar,
            text="Transaction",
            command=lambda: self.show_placeholder("Transaction"),
            **btn_style,
        ).pack(fill="x", padx=15, pady=5, ipady=6)
        tk.Button(
            sidebar,
            text="Report Generation",
            command=lambda: self.show_placeholder("Report Generation"),
            **btn_style,
        ).pack(fill="x", padx=15, pady=5, ipady=6)
        tk.Button(
            sidebar,
            text="System Statistics",
            command=lambda: self.show_placeholder("System Statistics"),
            **btn_style,
        ).pack(fill="x", padx=15, pady=5, ipady=6)
        tk.Button(
            sidebar, text="Exit", command=root.quit, **btn_style
        ).pack(fill="x", padx=15, pady=5, ipady=6)

        # Content Area
        self.content_area = tk.Frame(body_frame, bg=BG_COLOR)
        self.content_area.pack(
            side="right", fill="both", expand=True, padx=20, pady=15
        )

        self.show_file_maintenance()

    def clear_content(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()

    def show_placeholder(self, module_name):
        self.clear_content()

    # --- MAIN CATEGORY SELECTION MENU ---
    def show_file_maintenance(self):
        self.clear_content()

        lbl_head = tk.Label(
            self.content_area,
            text="File Maintenance",
            font=("Arial", 16, "bold"),
            bg=BG_COLOR,
            fg=HEADER_COLOR,
            anchor="w",
        )
        lbl_head.pack(fill="x")

        lbl_sub = tk.Label(
            self.content_area,
            text="Select a health-record category. Each selection contains Add, View, Search, Update, and Delete functions.",
            font=("Arial", 8),
            bg=BG_COLOR,
            fg="#555555",
            anchor="w",
            wraplength=650,
            justify="left",
        )
        lbl_sub.pack(fill="x", pady=(2, 12))

        # Bold category button text font
        cat_btn_style = {
            "font": ("Arial", 9, "bold"),
            "bg": CAT_BTN_COLOR,
            "fg": HEADER_COLOR,
            "bd": 1,
            "relief": "solid",
            "anchor": "w",
            "cursor": "hand2",
        }

        # Generates buttons for all 8 categories automatically
        for cat_name in MAINTENANCE_CONFIG.keys():
            tk.Button(
                self.content_area,
                text=cat_name,
                command=lambda name=cat_name: self.show_generic_crud(name),
                **cat_btn_style,
            ).pack(fill="x", pady=2, ipady=4, padx=5)

    # --- DYNAMIC CRUD MODULE FOR ANY CATEGORY ---
    def show_generic_crud(self, category_name):
        self.clear_content()

        config = MAINTENANCE_CONFIG[category_name]
        self.current_filename = config["file"]
        self.current_fields = config["fields"]
        self.records = load_records_from_file(self.current_filename)

        # Title
        tk.Label(
            self.content_area,
            text=category_name,
            font=("Arial", 14, "bold"),
            bg=BG_COLOR,
            fg=HEADER_COLOR,
        ).pack(anchor="w", pady=(0, 10))

        # Form Inputs
        form_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        form_frame.pack(fill="x", pady=5)

        self.entries = {}
        for idx, field_name in enumerate(self.current_fields):
            row, col = divmod(idx, 2)
            tk.Label(
                form_frame,
                text=f"{field_name}:",
                bg=BG_COLOR,
                font=("Arial", 9),
            ).grid(row=row, column=col * 2, sticky="e", padx=5, pady=2)
            entry = tk.Entry(form_frame, width=22)
            entry.grid(
                row=row, column=col * 2 + 1, sticky="w", padx=5, pady=2
            )
            self.entries[field_name] = entry

        # CRUD Action Buttons
        btn_box = tk.Frame(self.content_area, bg=BG_COLOR)
        btn_box.pack(fill="x", pady=10)

        crud_btn_style = {
            "font": ("Arial", 8, "bold"),
            "bg": BUTTON_COLOR,
            "fg": TEXT_COLOR,
            "bd": 0,
            "cursor": "hand2",
        }

        tk.Button(
            btn_box, text="Add Record", command=self.add_record, **crud_btn_style
        ).pack(side="left", padx=2)
        tk.Button(
            btn_box,
            text="View All",
            command=self.refresh_table,
            **crud_btn_style,
        ).pack(side="left", padx=2)
        tk.Button(
            btn_box, text="Search ID", command=self.search_record, **crud_btn_style
        ).pack(side="left", padx=2)
        tk.Button(
            btn_box,
            text="Update Record",
            command=self.update_record,
            **crud_btn_style,
        ).pack(side="left", padx=2)
        tk.Button(
            btn_box,
            text="Delete Record",
            command=self.delete_record,
            **crud_btn_style,
        ).pack(side="left", padx=2)
        tk.Button(
            btn_box,
            text="Back",
            command=self.show_file_maintenance,
            **crud_btn_style,
        ).pack(side="left", padx=2)

        # Dynamic Data Table
        table_frame = tk.Frame(self.content_area)
        table_frame.pack(fill="both", expand=True, pady=5)

        self.tree = ttk.Treeview(
            table_frame,
            columns=self.current_fields,
            show="headings",
            height=8,
        )
        for col in self.current_fields:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<ButtonRelease-1>", self.select_record)

        self.refresh_table()

    # --- CRUD ACTIONS & VALIDATIONS ---
    def refresh_table(self, data_list=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        display_list = data_list if data_list is not None else self.records
        for r in display_list:
            self.tree.insert("", "end", values=r)

    def add_record(self):
        new_record = [
            self.entries[field].get().strip() for field in self.current_fields
        ]
        primary_id = new_record[0]

        if not primary_id:
            messagebox.showwarning(
                "Warning", f"{self.current_fields[0]} is required."
            )
            return

        # Duplicate ID Validation
        if any(r[0] == primary_id for r in self.records):
            messagebox.showerror(
                "Error",
                f"Duplicate ID found! A record with {self.current_fields[0]} '{primary_id}' already exists.",
            )
            return

        self.records.append(new_record)
        save_records_to_file(self.current_filename, self.records)
        self.refresh_table()
        self.clear_entries()

    def search_record(self):
        search_id = (
            self.entries[self.current_fields[0]].get().strip().lower()
        )
        results = [r for r in self.records if search_id in r[0].lower()]
        self.refresh_table(results)

    def select_record(self, event):
        selected = self.tree.focus()
        if selected:
            v = self.tree.item(selected, "values")
            self.clear_entries()
            for idx, field in enumerate(self.current_fields):
                self.entries[field].insert(0, v[idx])

    def update_record(self):
        primary_id = self.entries[self.current_fields[0]].get().strip()
        for idx, r in enumerate(self.records):
            if r[0] == primary_id:
                updated_record = [
                    self.entries[field].get().strip()
                    for field in self.current_fields
                ]
                self.records[idx] = updated_record
                save_records_to_file(self.current_filename, self.records)
                self.refresh_table()
                self.clear_entries()
                return
        messagebox.showwarning("Error", "Record ID not found.")

    def delete_record(self):
        primary_id = self.entries[self.current_fields[0]].get().strip()
        self.records = [r for r in self.records if r[0] != primary_id]
        save_records_to_file(self.current_filename, self.records)
        self.refresh_table()
        self.clear_entries()

    def clear_entries(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = CentralizedSystemApp(root)
    root.mainloop()